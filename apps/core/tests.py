from html.parser import HTMLParser
from datetime import date, timedelta

from django.conf import settings
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from apps.accounts.models import UserProfile
from apps.learning.models import Attempt, Chapter, Course, CourseSetting, Question, StudyTask


class LanguageSelectionTests(TestCase):
    def test_guest_can_store_english_in_the_current_session(self):
        response = self.client.post(
            reverse("core:set-language"),
            {"language": "en", "next": reverse("core:home")},
        )

        self.assertRedirects(response, reverse("core:home"))
        self.assertEqual(self.client.session["interface_language"], "en")

    def test_locale_settings_only_advertise_traditional_chinese_and_english(self):
        self.assertEqual(settings.LANGUAGE_CODE, "zh-hant")
        self.assertEqual(dict(settings.LANGUAGES), {"zh-hant": "繁體中文", "en": "English"})
        self.assertIn("django.middleware.locale.LocaleMiddleware", settings.MIDDLEWARE)

    def test_invalid_language_and_external_return_url_fall_back_safely(self):
        response = self.client.post(
            reverse("core:set-language"),
            {"language": "fr", "next": "https://example.test/away"},
        )

        self.assertRedirects(response, reverse("core:home"))
        self.assertNotIn("interface_language", self.client.session)
        self.assertEqual(self.client.get(reverse("core:home"))["Content-Language"], "zh-hant")

    def test_guest_session_language_is_used_until_a_signed_in_profile_overrides_it(self):
        session = self.client.session
        session["interface_language"] = "en"
        session.save()

        self.assertEqual(self.client.get(reverse("core:home"))["Content-Language"], "en")

        user = get_user_model().objects.create_user(
            username="profile-locale-owner",
            password="test-password",
        )
        UserProfile.objects.create(user=user, language="zh-hant")
        self.client.force_login(user)

        self.assertEqual(self.client.get(reverse("core:overview"))["Content-Language"], "zh-hant")

    def test_english_profile_renders_translated_shared_navigation(self):
        user = get_user_model().objects.create_user(
            username="english-navigation-owner",
            password="test-password",
        )
        UserProfile.objects.create(user=user, language="en")
        self.client.force_login(user)

        response = self.client.get(reverse("core:overview"))

        self.assertContains(response, "Study overview")
        self.assertContains(response, "Calendar")
        self.assertContains(response, 'lang="en"')


class AnchorParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self._href = None
        self._text = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self._href = dict(attrs).get("href")
            self._text = []

    def handle_data(self, data):
        if self._href is not None:
            self._text.append(data)

    def handle_endtag(self, tag):
        if tag == "a" and self._href is not None:
            self.links.append(("".join(self._text).strip(), self._href))
            self._href = None
            self._text = []


class DashboardStructureParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stack = []
        self.section_ancestors = {}
        self.section_order = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        self.stack.append((tag, attributes))
        labelled_by = attributes.get("aria-labelledby")
        if tag == "section" and labelled_by:
            self.section_order.append(labelled_by)
            self.section_ancestors[labelled_by] = [
                ancestor_attributes.get("class", "")
                for _, ancestor_attributes in self.stack[:-1]
            ]

    def handle_endtag(self, tag):
        for index in range(len(self.stack) - 1, -1, -1):
            if self.stack[index][0] == tag:
                del self.stack[index:]
                break


class HomePageTests(TestCase):
    def test_default_login_redirect_targets_the_study_dashboard(self):
        self.assertEqual(settings.LOGIN_REDIRECT_URL, "core:overview")

    def test_guest_sees_the_public_homepage(self):
        response = self.client.get(reverse("core:home"))

        self.assertContains(response, "A LITTLE PLACE TO LEARN")
        self.assertContains(response, "備考英語")
        self.assertContains(response, "個人讀書安排")
        self.assertNotContains(response, "二次函數")
        self.assertNotContains(response, "小小提醒")
        self.assertNotContains(response, "今天的備考")

    def test_authenticated_user_still_sees_the_public_homepage(self):
        user = get_user_model().objects.create_user(
            username="home-test-user",
            password="test-password",
        )
        self.client.force_login(user)

        response = self.client.get(reverse("core:home"))

        self.assertContains(response, "A LITTLE PLACE TO LEARN")
        self.assertNotContains(response, "今天的備考")

    def test_dashboard_separates_only_the_users_tasks_for_today(self):
        user = get_user_model().objects.create_user(
            username="dashboard-owner",
            password="test-password",
        )
        other_user = get_user_model().objects.create_user(
            username="dashboard-other",
            password="test-password",
        )
        course = Course.objects.create(
            owner=user,
            name="統計學",
            code="STAT101",
        )
        StudyTask.objects.create(
            owner=user,
            scheduled_date=date.today(),
            title="今天未完成的安排",
            category="life",
        )
        StudyTask.objects.create(
            owner=user,
            scheduled_date=date.today(),
            title="今天已完成的安排",
            category="exam",
            course=course,
            is_completed=True,
        )
        StudyTask.objects.create(
            owner=other_user,
            scheduled_date=date.today(),
            title="其他使用者的安排",
        )
        StudyTask.objects.create(
            owner=user,
            scheduled_date=date(2026, 12, 8),
            title="不是今天的安排",
        )
        self.client.force_login(user)

        response = self.client.get(reverse("core:overview"))

        self.assertContains(response, "今天未完成的安排")
        self.assertContains(response, "今天已完成的安排")
        self.assertContains(response, "今日待辦")
        self.assertContains(response, "新增今天事項")
        self.assertContains(response, "查看行事曆")
        self.assertContains(response, "我的課程")
        self.assertContains(response, "dashboard-todo__category--life")
        self.assertContains(response, "dashboard-todo__category--exam")
        self.assertContains(response, "dashboard-todo--completed")
        self.assertContains(response, "統計學")
        self.assertContains(response, 'name="return_to" value="overview"')
        today_titles = [task.title for task in response.context["today_tasks"]]
        self.assertEqual(today_titles, ["今天未完成的安排", "今天已完成的安排"])
        self.assertNotContains(response, "其他使用者的安排")

    def test_dashboard_shows_an_empty_state_for_today(self):
        user = get_user_model().objects.create_user(
            username="dashboard-empty",
            password="test-password",
        )
        self.client.force_login(user)

        response = self.client.get(reverse("core:overview"))

        self.assertContains(response, "今天還沒有安排")
        self.assertContains(response, "新增今天事項")

    def test_dashboard_groups_daily_tasks_and_review_before_weekly_plan(self):
        user = get_user_model().objects.create_user(
            username="dashboard-column-owner",
            password="test-password",
        )
        self.client.force_login(user)

        response = self.client.get(reverse("core:overview"))

        parser = DashboardStructureParser()
        parser.feed(response.content.decode())
        daily_tasks_ancestors = parser.section_ancestors["today-tasks-title"]
        daily_review_ancestors = parser.section_ancestors["due-review-title"]
        weekly_plan_ancestors = parser.section_ancestors["weekly-plan-title"]

        self.assertIn("dashboard-column dashboard-column--daily", daily_tasks_ancestors)
        self.assertIn("dashboard-column dashboard-column--daily", daily_review_ancestors)
        self.assertNotIn("dashboard-column dashboard-column--daily", weekly_plan_ancestors)
        self.assertEqual(
            [
                section
                for section in parser.section_order
                if section
                in {"today-tasks-title", "due-review-title", "weekly-plan-title"}
            ],
            ["today-tasks-title", "due-review-title", "weekly-plan-title"],
        )

    def test_dashboard_keeps_review_in_daily_column_after_multiple_tasks(self):
        user = get_user_model().objects.create_user(
            username="dashboard-column-multiple-tasks",
            password="test-password",
        )
        StudyTask.objects.create(
            owner=user,
            scheduled_date=timezone.localdate(),
            title="第一項今日待辦",
        )
        StudyTask.objects.create(
            owner=user,
            scheduled_date=timezone.localdate(),
            title="第二項今日待辦",
        )
        self.client.force_login(user)

        response = self.client.get(reverse("core:overview"))

        parser = DashboardStructureParser()
        parser.feed(response.content.decode())
        self.assertIn(
            "dashboard-column dashboard-column--daily",
            parser.section_ancestors["due-review-title"],
        )

    def test_dashboard_shows_private_due_review_count_and_entry_point(self):
        user = get_user_model().objects.create_user(
            username="review-dashboard-owner", password="test-password"
        )
        other_user = get_user_model().objects.create_user(
            username="review-dashboard-other", password="test-password"
        )
        course = Course.objects.create(owner=user, name="線代", code="MATH301")
        CourseSetting.objects.create(course=course, review_interval=1)
        chapter = Chapter.objects.create(course=course, name="向量", order=1)
        due_question = Question.objects.create(chapter=chapter, title="自己的到期題")
        Attempt.objects.create(
            question=due_question,
            user=user,
            attempted_at=timezone.now() - timedelta(days=2),
            is_correct=False,
        )
        other_course = Course.objects.create(
            owner=other_user, name="他人課程", code="OTHER401"
        )
        CourseSetting.objects.create(course=other_course, review_interval=1)
        other_question = Question.objects.create(
            chapter=Chapter.objects.create(course=other_course, name="他人章節", order=1),
            title="他人的到期題",
        )
        Attempt.objects.create(
            question=other_question,
            user=other_user,
            attempted_at=timezone.now() - timedelta(days=2),
            is_correct=False,
        )
        self.client.force_login(user)

        response = self.client.get(reverse("core:overview"))

        self.assertContains(response, "今日複習")
        self.assertContains(response, "1 題到期")
        self.assertContains(response, reverse("learning:review"))
        self.assertNotContains(response, "自己的到期題")
        self.assertNotContains(response, "他人的到期題")

    def test_dashboard_shows_no_due_review_state(self):
        user = get_user_model().objects.create_user(
            username="no-review-dashboard", password="test-password"
        )
        self.client.force_login(user)

        response = self.client.get(reverse("core:overview"))

        self.assertContains(response, "0 題到期")
        self.assertContains(response, "目前沒有到期的複習題目。")

    def test_dashboard_builds_a_private_monday_to_sunday_week_plan(self):
        user = get_user_model().objects.create_user(
            username="week-plan-owner",
            password="test-password",
        )
        other_user = get_user_model().objects.create_user(
            username="week-plan-other",
            password="test-password",
        )
        today = timezone.localdate()
        monday = today - timedelta(days=today.weekday())
        sunday = monday + timedelta(days=6)
        StudyTask.objects.create(
            owner=user,
            scheduled_date=monday,
            title="本週第一項",
            category="study",
        )
        StudyTask.objects.create(
            owner=user,
            scheduled_date=sunday,
            title="本週最後一項",
            category="life",
            is_completed=True,
        )
        StudyTask.objects.create(
            owner=other_user,
            scheduled_date=monday,
            title="別人的本週事項",
        )
        StudyTask.objects.create(
            owner=user,
            scheduled_date=monday - timedelta(days=1),
            title="上週事項",
        )
        self.client.force_login(user)

        response = self.client.get(reverse("core:overview"))

        week_plan = response.context["week_plan"]
        self.assertEqual([day["date"] for day in week_plan], [monday + timedelta(days=offset) for offset in range(7)])
        self.assertEqual(week_plan[0]["weekday_label"], "週一")
        self.assertEqual([task.title for task in week_plan[0]["tasks"]], ["本週第一項"])
        self.assertEqual([task.title for task in week_plan[6]["tasks"]], ["本週最後一項"])
        self.assertEqual(week_plan[1]["tasks"], [])
        self.assertContains(response, "dashboard-grid--desktop")
        self.assertContains(response, "dashboard-card--today")
        self.assertContains(response, "dashboard-card--week")
        self.assertContains(response, "本週計畫")
        self.assertContains(response, "本週第一項")
        self.assertContains(response, "本週最後一項")
        self.assertContains(response, "weekly-plan__placeholder")
        self.assertContains(response, "weekly-plan__pill--study")
        self.assertContains(response, "weekly-plan__pill--life")
        self.assertNotContains(response, "別人的本週事項")
        self.assertNotContains(response, "你的課程、錯題、行事曆與待辦事項皆為私人")
