from datetime import date, datetime, timedelta, timezone
from io import BytesIO
from tempfile import TemporaryDirectory
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.core.files.storage import FileSystemStorage
from django.core.files.uploadedfile import SimpleUploadedFile
from django.db import IntegrityError, transaction
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils.datastructures import MultiValueDict
from PIL import Image

from . import models as learning_models
from .analytics import build_review_analytics
from .models import Course
from .review import get_due_review_questions


def question_image_upload(image_format="PNG", filename="question.bin"):
    image = Image.new("RGB", (8, 8), color="#82748E")
    image_bytes = BytesIO()
    image.save(image_bytes, format=image_format)
    return SimpleUploadedFile(filename, image_bytes.getvalue(), content_type="image/test")


def padded_question_image_upload(size):
    upload = question_image_upload()
    return SimpleUploadedFile(
        "question.png",
        upload.read() + (b"\x00" * (size - upload.size)),
        content_type="image/png",
    )


class DueReviewQueueTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="review-owner", password="test-password"
        )
        self.other_user = get_user_model().objects.create_user(
            username="other-review-owner", password="test-password"
        )
        self.course = Course.objects.create(
            owner=self.user, name="統計", code="STAT201"
        )
        self.chapter = learning_models.Chapter.objects.create(
            course=self.course, name="機率", order=1
        )

    def question_with_attempt(self, title, attempted_at, is_correct, confidence=""):
        question = learning_models.Question.objects.create(
            chapter=self.chapter, title=title
        )
        learning_models.Attempt.objects.create(
            question=question,
            user=self.user,
            attempted_at=attempted_at,
            is_correct=is_correct,
            confidence=confidence,
        )
        return question

    def test_includes_only_questions_due_on_or_before_today(self):
        learning_models.CourseSetting.objects.create(
            course=self.course, review_interval=3
        )
        due = self.question_with_attempt(
            "到期", datetime(2026, 11, 27, 9, tzinfo=timezone.utc), False
        )
        not_due = self.question_with_attempt(
            "未到期", datetime(2026, 11, 28, 9, tzinfo=timezone.utc), False
        )
        no_attempt = learning_models.Question.objects.create(
            chapter=self.chapter, title="尚未重做"
        )

        queue = get_due_review_questions(self.user, date(2026, 11, 30))

        self.assertEqual(queue, [due])
        self.assertNotIn(not_due, queue)
        self.assertNotIn(no_attempt, queue)

    def test_excludes_questions_without_a_course_setting_or_owned_by_another_user(self):
        no_setting = self.question_with_attempt(
            "無設定", datetime(2026, 11, 20, 9, tzinfo=timezone.utc), False
        )
        other_course = Course.objects.create(
            owner=self.other_user, name="他人課程", code="OTHER201"
        )
        other_chapter = learning_models.Chapter.objects.create(
            course=other_course, name="他人章節", order=1
        )
        learning_models.CourseSetting.objects.create(
            course=other_course, review_interval=3
        )
        other_question = learning_models.Question.objects.create(
            chapter=other_chapter, title="他人題目"
        )
        learning_models.Attempt.objects.create(
            question=other_question,
            user=self.other_user,
            attempted_at=datetime(2026, 11, 20, 9, tzinfo=timezone.utc),
            is_correct=False,
        )

        queue = get_due_review_questions(self.user, date(2026, 11, 30))

        self.assertNotIn(no_setting, queue)
        self.assertNotIn(other_question, queue)

    def test_orders_incorrect_and_less_confident_questions_first(self):
        learning_models.CourseSetting.objects.create(
            course=self.course, review_interval=1
        )
        correct_familiar = self.question_with_attempt(
            "答對熟悉", datetime(2026, 11, 20, 9, tzinfo=timezone.utc), True,
            learning_models.Attempt.Confidence.FAMILIAR,
        )
        incorrect_ordinary = self.question_with_attempt(
            "答錯普通", datetime(2026, 11, 20, 9, tzinfo=timezone.utc), False,
            learning_models.Attempt.Confidence.ORDINARY,
        )
        incorrect_unfamiliar = self.question_with_attempt(
            "答錯不熟", datetime(2026, 11, 20, 9, tzinfo=timezone.utc), False,
            learning_models.Attempt.Confidence.UNFAMILIAR,
        )
        correct_blank = self.question_with_attempt(
            "答對空白", datetime(2026, 11, 20, 9, tzinfo=timezone.utc), True
        )

        queue = get_due_review_questions(self.user, date(2026, 11, 30))

        self.assertEqual(
            queue,
            [incorrect_unfamiliar, incorrect_ordinary, correct_familiar, correct_blank],
        )


class ReviewViewTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="review-view-owner", password="test-password"
        )
        self.other_user = get_user_model().objects.create_user(
            username="review-view-other", password="test-password"
        )
        self.course = Course.objects.create(
            owner=self.user, name="微積分", code="CAL201"
        )
        learning_models.CourseSetting.objects.create(
            course=self.course, review_interval=1
        )
        self.chapter = learning_models.Chapter.objects.create(
            course=self.course, name="極限", order=1
        )
        self.question = self.create_due_question("第一題")
        self.next_question = self.create_due_question("第二題")
        self.url = reverse("learning:review")

    def create_due_question(self, title):
        question = learning_models.Question.objects.create(
            chapter=self.chapter, title=title
        )
        learning_models.Attempt.objects.create(
            question=question,
            user=self.user,
            attempted_at=datetime.now(timezone.utc) - timedelta(days=2),
            is_correct=False,
            confidence="unfamiliar",
        )
        return question

    def test_submission_creates_attempt_and_shows_the_next_due_question(self):
        self.client.force_login(self.user)

        response = self.client.post(
            self.url,
            {
                "question_id": self.question.id,
                "is_correct": "True",
                "confidence": "ordinary",
                "note": "這次會了",
            },
        )

        self.assertRedirects(response, self.url)
        self.assertEqual(self.question.attempts.filter(user=self.user).count(), 2)
        next_response = self.client.get(self.url)
        self.assertContains(next_response, "第二題")
        self.assertNotContains(next_response, "第一題")

    def test_rejects_stale_or_foreign_question_submissions(self):
        foreign_course = Course.objects.create(
            owner=self.other_user, name="他人課程", code="OTHER301"
        )
        foreign_chapter = learning_models.Chapter.objects.create(
            course=foreign_course, name="他人章節", order=1
        )
        foreign_question = learning_models.Question.objects.create(
            chapter=foreign_chapter, title="他人題目"
        )
        self.client.force_login(self.user)

        response = self.client.post(
            self.url,
            {"question_id": foreign_question.id, "is_correct": "True"},
        )

        self.assertRedirects(response, self.url)
        self.assertFalse(learning_models.Attempt.objects.filter(question=foreign_question).exists())

    def test_empty_queue_shows_session_summary_after_completion(self):
        self.next_question.attempts.all().delete()
        self.client.force_login(self.user)
        response = self.client.post(
            self.url,
            {"question_id": self.question.id, "is_correct": "False", "confidence": "unfamiliar"},
        )

        self.assertRedirects(response, self.url)
        completed_response = self.client.get(self.url)
        self.assertContains(completed_response, "本次完成 1 題，其中答對 0 題、答錯 1 題。")

    def test_review_created_attempt_is_visible_and_editable_on_question_detail(self):
        self.next_question.attempts.all().delete()
        self.client.force_login(self.user)
        self.client.post(
            self.url,
            {
                "question_id": self.question.id,
                "is_correct": "True",
                "confidence": "familiar",
                "note": "複習後掌握",
            },
        )
        review_attempt = self.question.attempts.order_by("-created_at").first()

        detail_response = self.client.get(
            reverse("learning:question-detail", args=[self.question.id])
        )

        self.assertContains(detail_response, "複習後掌握")
        self.assertContains(
            detail_response,
            reverse("learning:attempt-edit", args=[self.question.id, review_attempt.id]),
        )

    def test_review_submission_keeps_two_existing_attempts_and_adds_a_third(self):
        self.next_question.attempts.all().delete()
        learning_models.Attempt.objects.create(
            question=self.question,
            user=self.user,
            attempted_at=datetime.now(timezone.utc) - timedelta(days=2),
            is_correct=True,
            confidence="ordinary",
            note="第二筆既有紀錄",
        )
        self.client.force_login(self.user)

        response = self.client.post(
            self.url,
            {
                "question_id": self.question.id,
                "is_correct": "True",
                "confidence": "familiar",
                "note": "連續複習新增紀錄",
            },
        )

        self.assertRedirects(response, self.url)
        attempts = self.question.attempts.filter(user=self.user)
        self.assertEqual(attempts.count(), 3)
        self.assertEqual(
            set(attempts.values_list("note", flat=True)),
            {"", "第二筆既有紀錄", "連續複習新增紀錄"},
        )


class ReviewAnalyticsTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="analytics-owner", password="test-password"
        )
        self.other_user = get_user_model().objects.create_user(
            username="analytics-other", password="test-password"
        )
        self.course = self.create_course("統計學", "STAT301", target_accuracy=80)
        self.chapter = self.create_chapter(self.course, "機率", order=1)
        self.url = reverse("learning:review-analytics")

    def create_course(self, name, code, target_accuracy=80, owner=None):
        course = Course.objects.create(
            owner=owner or self.user,
            name=name,
            code=code,
        )
        learning_models.CourseSetting.objects.create(
            course=course,
            target_accuracy=target_accuracy,
            review_interval=1,
        )
        return course

    def create_chapter(self, course, name, order=1):
        return learning_models.Chapter.objects.create(
            course=course,
            name=name,
            order=order,
        )

    def create_attempt(self, chapter, title, attempted_at, is_correct, user=None, confidence=""):
        question = learning_models.Question.objects.create(chapter=chapter, title=title)
        learning_models.Attempt.objects.create(
            question=question,
            user=user or self.user,
            attempted_at=attempted_at,
            is_correct=is_correct,
            confidence=confidence,
        )
        return question

    def test_weakness_summaries_use_only_the_requesting_users_attempts(self):
        weak_chapter = self.create_chapter(self.course, "分配", order=2)
        self.create_attempt(
            self.chapter, "答對", datetime(2026, 12, 12, 9, tzinfo=timezone.utc), True
        )
        self.create_attempt(
            weak_chapter, "答錯一", datetime(2026, 12, 12, 10, tzinfo=timezone.utc), False
        )
        self.create_attempt(
            weak_chapter, "答錯二", datetime(2026, 12, 12, 11, tzinfo=timezone.utc), False
        )
        other_course = self.create_course(
            "他人課程", "OTHER301", owner=self.other_user
        )
        other_chapter = self.create_chapter(other_course, "他人章節")
        self.create_attempt(
            other_chapter,
            "他人答錯",
            datetime(2026, 12, 12, 12, tzinfo=timezone.utc),
            False,
            user=self.other_user,
        )

        analytics = build_review_analytics(self.user, current_date=date(2026, 12, 13))

        self.assertEqual(analytics["courses"][0]["name"], "統計學")
        self.assertEqual(analytics["courses"][0]["attempt_count"], 3)
        self.assertEqual(analytics["courses"][0]["correct_count"], 1)
        self.assertEqual(analytics["courses"][0]["accuracy"], 33)
        self.assertTrue(analytics["courses"][0]["below_target"])
        self.assertEqual([item["name"] for item in analytics["chapters"]], ["分配", "機率"])
        self.assertNotIn("他人課程", [item["name"] for item in analytics["courses"]])

    def test_trend_compares_two_consecutive_seven_day_windows(self):
        self.create_attempt(
            self.chapter, "近期答對一", datetime(2026, 12, 7, 9, tzinfo=timezone.utc), True
        )
        self.create_attempt(
            self.chapter, "近期答對二", datetime(2026, 12, 13, 9, tzinfo=timezone.utc), True
        )
        self.create_attempt(
            self.chapter, "近期答錯一", datetime(2026, 12, 8, 9, tzinfo=timezone.utc), False
        )
        self.create_attempt(
            self.chapter, "近期答錯二", datetime(2026, 12, 9, 9, tzinfo=timezone.utc), False
        )
        self.create_attempt(
            self.chapter, "前期答對", datetime(2026, 11, 30, 9, tzinfo=timezone.utc), True
        )
        for day in range(1, 4):
            self.create_attempt(
                self.chapter,
                f"前期答錯{day}",
                datetime(2026, 11, 30, 9, tzinfo=timezone.utc) + timedelta(days=day),
                False,
            )

        analytics = build_review_analytics(self.user, current_date=date(2026, 12, 13))

        self.assertEqual(analytics["trend"]["recent_accuracy"], 50)
        self.assertEqual(analytics["trend"]["previous_accuracy"], 25)
        self.assertEqual(analytics["trend"]["status"], "improving")

    def test_trend_is_insufficient_when_a_window_has_no_attempts(self):
        self.create_attempt(
            self.chapter, "近期答對", datetime(2026, 12, 12, 9, tzinfo=timezone.utc), True
        )

        analytics = build_review_analytics(self.user, current_date=date(2026, 12, 13))

        self.assertEqual(analytics["trend"]["status"], "insufficient")
        self.assertIsNone(analytics["trend"]["previous_accuracy"])

    def test_today_priority_reuses_the_first_five_due_questions_in_order(self):
        for index in range(6):
            self.create_attempt(
                self.chapter,
                f"到期題 {index + 1}",
                datetime(2026, 12, 10, 9, tzinfo=timezone.utc),
                False,
                confidence=learning_models.Attempt.Confidence.UNFAMILIAR,
            )

        analytics = build_review_analytics(self.user, current_date=date(2026, 12, 13))
        expected_queue = get_due_review_questions(self.user, date(2026, 12, 13))

        self.assertEqual(analytics["due_question_count"], 6)
        self.assertEqual(analytics["due_questions"], expected_queue[:5])

    def test_today_priority_is_empty_without_due_questions(self):
        analytics = build_review_analytics(self.user, current_date=date(2026, 12, 13))

        self.assertEqual(analytics["due_question_count"], 0)
        self.assertEqual(analytics["due_questions"], [])

    def test_analytics_page_renders_private_summaries_and_review_entry(self):
        self.create_attempt(
            self.chapter, "到期題", datetime.now(timezone.utc) - timedelta(days=2), False
        )
        other_course = self.create_course("他人課程", "OTHER301", owner=self.other_user)
        other_chapter = self.create_chapter(other_course, "他人章節")
        self.create_attempt(
            other_chapter,
            "他人題目",
            datetime.now(timezone.utc) - timedelta(days=2),
            False,
            user=self.other_user,
        )
        self.client.force_login(self.user)

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "今日優先複習")
        self.assertContains(response, "近期正確率")
        self.assertContains(response, "課程與章節弱點")
        self.assertContains(response, "到期題")
        self.assertContains(response, reverse("learning:review"))
        self.assertNotContains(response, "他人課程")

    def test_analytics_page_requires_login_and_explains_empty_data(self):
        guest_response = self.client.get(self.url)
        self.assertEqual(guest_response.status_code, 302)

        self.client.force_login(self.user)
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "還沒有重做紀錄")
        self.assertContains(response, "尚沒有足夠作答紀錄")
        self.assertContains(response, "目前沒有到期的複習題目")


class StudyTaskModelTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="study-task-owner",
            password="test-password",
        )

    def test_allows_multiple_tasks_on_the_same_day_with_safe_defaults(self):
        self.assertTrue(hasattr(learning_models, "StudyTask"))
        study_task = learning_models.StudyTask

        first = study_task.objects.create(
            owner=self.user,
            scheduled_date=date(2026, 12, 8),
            title="閱讀第二章",
        )
        second = study_task.objects.create(
            owner=self.user,
            scheduled_date=date(2026, 12, 8),
            title="整理錯題",
        )

        self.assertFalse(first.is_completed)
        self.assertIsNone(first.course)
        self.assertEqual(first.notes, "")
        self.assertEqual(
            list(study_task.objects.filter(owner=self.user)),
            [first, second],
        )

    def test_defaults_tasks_to_general_category_from_fixed_choices(self):
        task = learning_models.StudyTask.objects.create(
            owner=self.user,
            scheduled_date=date(2026, 12, 8),
            title="繳交報告",
        )

        self.assertEqual(task.category, "general")
        self.assertEqual(
            dict(learning_models.StudyTask.Category.choices)["life"],
            "生活提醒",
        )

    def test_keeps_tasks_owned_by_their_creators(self):
        other_user = get_user_model().objects.create_user(
            username="other-study-task-owner",
            password="test-password",
        )
        self.assertTrue(hasattr(learning_models, "StudyTask"))
        study_task = learning_models.StudyTask

        own_task = study_task.objects.create(
            owner=self.user,
            scheduled_date=date(2026, 12, 8),
            title="自己的安排",
        )
        study_task.objects.create(
            owner=other_user,
            scheduled_date=date(2026, 12, 8),
            title="他人的安排",
        )

        self.assertEqual(
            list(study_task.objects.filter(owner=self.user)),
            [own_task],
        )


class TimedStudyRecordModelTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="timer-owner", password="test-password"
        )
        self.course = Course.objects.create(
            owner=self.user, name="機率概論", code="STAT301"
        )

    def test_owner_has_at_most_one_active_study_timer(self):
        active_timer = learning_models.ActiveStudyTimer
        active_timer.objects.create(
            owner=self.user,
            course=self.course,
            mode="count_up",
            phase="focus",
        )

        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                active_timer.objects.create(
                    owner=self.user,
                    course=self.course,
                    mode="pomodoro",
                    phase="focus",
                    focus_minutes=25,
                    break_minutes=5,
                )

    def test_completed_record_survives_course_deletion_without_course_relation(self):
        record = learning_models.StudyRecord.objects.create(
            owner=self.user,
            course=self.course,
            mode="count_up",
            started_at=datetime(2026, 12, 1, 9, tzinfo=timezone.utc),
            ended_at=datetime(2026, 12, 1, 9, 25, tzinfo=timezone.utc),
            focus_seconds=25 * 60,
        )

        self.course.delete()
        record.refresh_from_db()

        self.assertIsNone(record.course)
        self.assertEqual(record.focus_seconds, 25 * 60)


class StudyTimerSetupViewTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="timer-setup-owner", password="test-password"
        )
        self.other_user = get_user_model().objects.create_user(
            username="timer-setup-other", password="test-password"
        )
        self.course = Course.objects.create(
            owner=self.user, name="機率概論", code="STAT302"
        )
        self.other_course = Course.objects.create(
            owner=self.other_user, name="他人課程", code="OTHER302"
        )
        self.start_url = reverse("learning:study-timer-start")

    def test_owner_starts_configurable_pomodoro_timer(self):
        self.client.force_login(self.user)

        response = self.client.post(
            self.start_url,
            {
                "course": self.course.id,
                "mode": "pomodoro",
                "focus_minutes": 30,
                "break_minutes": 10,
            },
        )

        self.assertRedirects(response, reverse("learning:study-timer"))
        timer = learning_models.ActiveStudyTimer.objects.get(owner=self.user)
        self.assertEqual(timer.course, self.course)
        self.assertEqual(timer.mode, "pomodoro")
        self.assertEqual((timer.focus_minutes, timer.break_minutes), (30, 10))

    def test_rejects_foreign_course_and_invalid_pomodoro_duration(self):
        self.client.force_login(self.user)

        foreign_response = self.client.post(
            self.start_url,
            {"course": self.other_course.id, "mode": "count_up"},
        )
        invalid_duration_response = self.client.post(
            self.start_url,
            {
                "course": self.course.id,
                "mode": "pomodoro",
                "focus_minutes": 0,
                "break_minutes": "five",
            },
        )

        self.assertEqual(foreign_response.status_code, 400)
        self.assertEqual(invalid_duration_response.status_code, 400)
        self.assertFalse(learning_models.ActiveStudyTimer.objects.exists())

    def test_timer_page_guides_learner_without_courses_to_create_one(self):
        learner_without_courses = get_user_model().objects.create_user(
            username="timer-empty-owner", password="test-password"
        )
        self.client.force_login(learner_without_courses)

        response = self.client.get(reverse("learning:study-timer"))

        self.assertContains(response, "需要先建立一門課程")
        self.assertContains(response, reverse("learning:course-create"))
        self.assertNotContains(response, 'data-timer-start-form')


class StudyTimerLifecycleViewTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="timer-lifecycle-owner", password="test-password"
        )
        self.course = Course.objects.create(
            owner=self.user, name="機率概論", code="STAT303"
        )
        self.now = datetime(2026, 12, 1, 10, tzinfo=timezone.utc)
        self.client.force_login(self.user)

    def test_ending_count_up_records_server_derived_focus_seconds(self):
        learning_models.ActiveStudyTimer.objects.create(
            owner=self.user,
            course=self.course,
            mode="count_up",
            phase="focus",
            phase_started_at=self.now - timedelta(minutes=42),
        )

        with patch("apps.learning.views.timezone.now", return_value=self.now):
            response = self.client.post(reverse("learning:study-timer-stop"))

        self.assertRedirects(response, reverse("learning:study-timer"))
        record = learning_models.StudyRecord.objects.get(owner=self.user)
        self.assertEqual(record.focus_seconds, 42 * 60)
        self.assertFalse(learning_models.ActiveStudyTimer.objects.exists())

    def test_ending_pomodoro_during_break_excludes_break_seconds(self):
        learning_models.ActiveStudyTimer.objects.create(
            owner=self.user,
            course=self.course,
            mode="pomodoro",
            phase="break",
            phase_started_at=self.now - timedelta(minutes=4),
            focus_minutes=25,
            break_minutes=5,
            accumulated_focus_seconds=25 * 60,
        )

        with patch("apps.learning.views.timezone.now", return_value=self.now):
            self.client.post(reverse("learning:study-timer-stop"))

        self.assertEqual(
            learning_models.StudyRecord.objects.get(owner=self.user).focus_seconds,
            25 * 60,
        )

    def test_discard_removes_timer_without_creating_record(self):
        learning_models.ActiveStudyTimer.objects.create(
            owner=self.user,
            course=self.course,
            mode="count_up",
            phase="focus",
        )

        response = self.client.post(reverse("learning:study-timer-discard"))

        self.assertRedirects(response, reverse("learning:study-timer"))
        self.assertFalse(learning_models.ActiveStudyTimer.objects.exists())
        self.assertFalse(learning_models.StudyRecord.objects.exists())

    def test_ending_timer_confirms_save_and_links_to_review(self):
        learning_models.ActiveStudyTimer.objects.create(
            owner=self.user,
            course=self.course,
            mode="count_up",
            phase="focus",
            phase_started_at=self.now - timedelta(minutes=5),
        )

        with patch("apps.learning.views.timezone.now", return_value=self.now):
            response = self.client.post(
                reverse("learning:study-timer-stop"), follow=True
            )

        self.assertContains(response, "讀書時間已儲存")
        self.assertContains(response, reverse("learning:study-time-review"))

    def test_discarding_timer_confirms_nothing_was_saved(self):
        learning_models.ActiveStudyTimer.objects.create(
            owner=self.user,
            course=self.course,
            mode="count_up",
            phase="focus",
        )

        response = self.client.post(
            reverse("learning:study-timer-discard"), follow=True
        )

        self.assertContains(response, "沒有儲存讀書紀錄")


class StudyTimerRecoveryViewTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="timer-recovery-owner", password="test-password"
        )
        self.course = Course.objects.create(
            owner=self.user, name="機率概論", code="STAT304"
        )
        self.now = datetime(2026, 12, 1, 10, tzinfo=timezone.utc)
        self.client.force_login(self.user)

    def test_reload_returns_existing_count_up_timer_without_creating_another(self):
        timer = learning_models.ActiveStudyTimer.objects.create(
            owner=self.user,
            course=self.course,
            mode="count_up",
            phase="focus",
            phase_started_at=self.now - timedelta(minutes=15),
        )

        with patch("apps.learning.views.timezone.now", return_value=self.now):
            response = self.client.get(reverse("learning:study-timer"))
        self.client.post(
            reverse("learning:study-timer-start"),
            {"course": self.course.id, "mode": "count_up"},
        )

        self.assertEqual(response.context["active_timer"].pk, timer.pk)
        self.assertEqual(learning_models.ActiveStudyTimer.objects.count(), 1)

    def test_reload_advances_completed_pomodoro_focus_to_break(self):
        timer = learning_models.ActiveStudyTimer.objects.create(
            owner=self.user,
            course=self.course,
            mode="pomodoro",
            phase="focus",
            phase_started_at=self.now - timedelta(minutes=25),
            focus_minutes=25,
            break_minutes=5,
        )

        with patch("apps.learning.views.timezone.now", return_value=self.now):
            response = self.client.get(reverse("learning:study-timer"))

        timer.refresh_from_db()
        self.assertEqual(response.status_code, 200)
        self.assertEqual(timer.phase, "break")
        self.assertEqual(timer.accumulated_focus_seconds, 25 * 60)

    def test_reload_after_completed_break_waits_for_continue_confirmation(self):
        timer = learning_models.ActiveStudyTimer.objects.create(
            owner=self.user,
            course=self.course,
            mode="pomodoro",
            phase="break",
            phase_started_at=self.now - timedelta(minutes=5),
            focus_minutes=25,
            break_minutes=5,
            accumulated_focus_seconds=25 * 60,
        )

        with patch("apps.learning.views.timezone.now", return_value=self.now):
            response = self.client.get(reverse("learning:study-timer"))

        timer.refresh_from_db()
        self.assertEqual(timer.phase, "break")
        self.assertTrue(response.context["awaiting_continue"])
        self.assertContains(response, "繼續讀書")
        self.assertContains(response, "要繼續讀書嗎？")

    def test_continue_after_completed_break_starts_new_focus_phase(self):
        timer = learning_models.ActiveStudyTimer.objects.create(
            owner=self.user,
            course=self.course,
            mode="pomodoro",
            phase="break",
            phase_started_at=self.now - timedelta(minutes=5),
            focus_minutes=25,
            break_minutes=5,
            accumulated_focus_seconds=25 * 60,
        )

        with patch("apps.learning.views.timezone.now", return_value=self.now):
            response = self.client.post(reverse("learning:study-timer-continue"), follow=True)

        self.assertContains(response, "休息結束，開始下一輪讀書")
        self.assertEqual(learning_models.ActiveStudyTimer.objects.filter(owner=self.user).count(), 1)
        timer.refresh_from_db()
        self.assertEqual(timer.phase, "focus")
        self.assertEqual(timer.phase_started_at, self.now)
        self.assertEqual(timer.accumulated_focus_seconds, 25 * 60)


class StudyTimeReviewViewTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="timer-review-owner", password="test-password"
        )
        self.other_user = get_user_model().objects.create_user(
            username="timer-review-other", password="test-password"
        )
        self.probability = Course.objects.create(owner=self.user, name="機率概論", code="STAT305")
        self.algebra = Course.objects.create(owner=self.user, name="線性代數", code="MATH305")
        self.client.force_login(self.user)

    def record(self, course, minutes, ended_at):
        return learning_models.StudyRecord.objects.create(
            owner=self.user,
            course=course,
            mode="count_up",
            started_at=ended_at - timedelta(minutes=minutes),
            ended_at=ended_at,
            focus_seconds=minutes * 60,
        )

    def test_monthly_review_groups_only_owners_completed_records(self):
        self.record(self.probability, 75, datetime(2026, 12, 1, 9, tzinfo=timezone.utc))
        self.record(self.algebra, 45, datetime(2026, 12, 2, 9, tzinfo=timezone.utc))
        self.record(self.probability, 25, datetime(2026, 11, 30, 23, 59, tzinfo=timezone.utc))
        learning_models.StudyRecord.objects.create(
            owner=self.other_user,
            course=Course.objects.create(owner=self.other_user, name="他人課程", code="OTHER305"),
            mode="count_up",
            started_at=datetime(2026, 12, 3, 9, tzinfo=timezone.utc),
            ended_at=datetime(2026, 12, 3, 10, 30, tzinfo=timezone.utc),
            focus_seconds=90 * 60,
        )

        response = self.client.get(reverse("learning:study-time-review"), {"month": "2026-12"})

        self.assertEqual(response.context["total_focus_seconds"], 120 * 60)
        self.assertEqual(
            {(row["course_name"], row["focus_seconds"]) for row in response.context["course_totals"]},
            {("機率概論", 75 * 60), ("線性代數", 45 * 60)},
        )

    def test_deleted_course_is_retained_as_deleted_course_group(self):
        record = self.record(self.probability, 50, datetime(2026, 12, 1, 9, tzinfo=timezone.utc))
        self.probability.delete()

        response = self.client.get(reverse("learning:study-time-review"), {"month": "2026-12"})

        self.assertEqual(record.focus_seconds, 50 * 60)
        self.assertEqual(
            response.context["course_totals"],
            [{
                "course_name": "已刪除課程",
                "focus_seconds": 50 * 60,
                "focus_duration": "50 分鐘",
            }],
        )

    def test_review_renders_readable_durations_and_selected_month(self):
        self.record(self.probability, 75, datetime(2026, 11, 1, 9, tzinfo=timezone.utc))
        self.record(self.algebra, 45, datetime(2026, 11, 2, 9, tzinfo=timezone.utc))

        response = self.client.get(reverse("learning:study-time-review"), {"month": "2026-11"})

        self.assertContains(response, "2 小時 0 分鐘")
        self.assertContains(response, "1 小時 15 分鐘")
        self.assertContains(response, "45 分鐘")
        self.assertContains(response, 'value="2026-11"')


class QuestionImageAndAttemptModelTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="question-record-owner",
            password="test-password",
        )
        self.course = Course.objects.create(
            owner=self.user,
            name="機率",
            code="STAT101",
        )
        self.chapter = learning_models.Chapter.objects.create(
            course=self.course,
            name="機率分配",
            order=1,
        )

    def test_question_images_and_attempts_keep_independent_records(self):
        question = learning_models.Question.objects.create(
            chapter=self.chapter,
            title="",
        )
        first_image = learning_models.QuestionImage.objects.create(
            question=question,
            image="question-images/1/first.png",
            caption="題目截圖",
            sort_order=0,
        )
        second_image = learning_models.QuestionImage.objects.create(
            question=question,
            image="question-images/1/second.png",
            sort_order=1,
        )
        attempt = learning_models.Attempt.objects.create(
            question=question,
            user=self.user,
            is_correct=False,
            confidence=learning_models.Attempt.Confidence.UNFAMILIAR,
            note="忘記條件機率公式",
        )

        self.assertEqual(question.title, "")
        self.assertEqual(str(question), "未命名錯題")
        self.assertEqual(
            list(question.images.all()),
            [first_image, second_image],
        )
        self.assertEqual(question.attempts.get(), attempt)
        self.assertEqual(attempt.user, self.user)
        self.assertIsNotNone(attempt.attempted_at)
        self.assertEqual(
            dict(learning_models.Attempt.Confidence.choices)["unfamiliar"],
            "不熟悉",
        )

    def test_question_image_and_attempt_are_registered_in_django_admin(self):
        from django.contrib import admin

        self.assertIn(learning_models.QuestionImage, admin.site._registry)
        self.assertIn(learning_models.Attempt, admin.site._registry)


class QuestionImageStorageLifecycleTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="question-image-storage-owner",
            password="test-password",
        )
        self.course = Course.objects.create(
            owner=self.user,
            name="線性代數",
            code="MATH201",
        )
        chapter = learning_models.Chapter.objects.create(
            course=self.course,
            name="矩陣",
            order=1,
        )
        self.question = learning_models.Question.objects.create(
            chapter=chapter,
            title="矩陣乘法",
        )
        self.private_directory = TemporaryDirectory()
        self.private_storage = FileSystemStorage(location=self.private_directory.name)
        self.image_field = learning_models.QuestionImage._meta.get_field("image")
        self.original_storage = self.image_field.storage
        self.image_field.storage = self.private_storage
        self.addCleanup(self.private_directory.cleanup)
        self.addCleanup(setattr, self.image_field, "storage", self.original_storage)

    def create_image(self, filename):
        return learning_models.QuestionImage.objects.create(
            question=self.question,
            image=question_image_upload(filename=filename),
        )

    def test_deleting_an_image_removes_its_private_storage_object_after_commit(self):
        image = self.create_image("first.png")
        saved_name = image.image.name

        self.assertTrue(self.private_storage.exists(saved_name))
        with self.captureOnCommitCallbacks(execute=True):
            image.delete()

        self.assertFalse(self.private_storage.exists(saved_name))

    def test_deleting_a_question_removes_all_related_private_storage_objects(self):
        first_image = self.create_image("first.png")
        second_image = self.create_image("second.png")
        saved_names = [first_image.image.name, second_image.image.name]

        with self.captureOnCommitCallbacks(execute=True):
            self.question.delete()

        self.assertFalse(any(self.private_storage.exists(name) for name in saved_names))

    def test_deleting_a_course_removes_related_private_storage_objects(self):
        image = self.create_image("course-image.png")
        saved_name = image.image.name

        with self.captureOnCommitCallbacks(execute=True):
            self.course.delete()

        self.assertFalse(self.private_storage.exists(saved_name))


class QuestionFormValidationTests(TestCase):
    def make_form(self, data=None, images=None, existing_image_count=0):
        from .forms import QuestionForm

        return QuestionForm(
            data=data or {},
            files=MultiValueDict({"images": images or []}),
            existing_image_count=existing_image_count,
        )

    def test_accepts_text_only_image_only_and_mixed_question_content(self):
        text_only = self.make_form(data={"title": "中位數", "content": "求中位數"})
        image_only = self.make_form(images=[question_image_upload("PNG")])
        mixed = self.make_form(
            data={"title": "積分"},
            images=[
                question_image_upload("JPEG", "first.data"),
                question_image_upload("WEBP", "second.data"),
            ],
        )

        self.assertTrue(text_only.is_valid(), text_only.errors)
        self.assertTrue(image_only.is_valid(), image_only.errors)
        self.assertTrue(mixed.is_valid(), mixed.errors)
        self.assertEqual(image_only.cleaned_data["title"], "")
        self.assertEqual(len(mixed.cleaned_data["images"]), 2)
        self.assertTrue(mixed.cleaned_data["images"][0].name.endswith(".jpg"))
        self.assertTrue(mixed.cleaned_data["images"][1].name.endswith(".webp"))

    def test_rejects_empty_questions_and_invalid_image_uploads(self):
        empty = self.make_form()
        corrupt = self.make_form(images=[SimpleUploadedFile("fake.png", b"not an image")])
        gif = self.make_form(images=[question_image_upload("GIF")])
        too_large = self.make_form(images=[padded_question_image_upload(5 * 1024 * 1024 + 1)])

        for form in (empty, corrupt, gif, too_large):
            with self.subTest(form=form):
                self.assertFalse(form.is_valid())

        self.assertIn("__all__", empty.errors)
        self.assertIn("images", corrupt.errors)
        self.assertIn("images", gif.errors)
        self.assertIn("images", too_large.errors)

    def test_rejects_more_than_five_images_including_existing_images(self):
        too_many_new = self.make_form(
            images=[question_image_upload(filename=f"{index}.png") for index in range(6)]
        )
        too_many_total = self.make_form(
            images=[question_image_upload(filename=f"{index}.png") for index in range(4)],
            existing_image_count=2,
        )

        self.assertFalse(too_many_new.is_valid())
        self.assertIn("images", too_many_new.errors)
        self.assertFalse(too_many_total.is_valid())
        self.assertIn("images", too_many_total.errors)


class QuestionLifecycleViewTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="question-view-owner",
            password="test-password",
        )
        self.other_user = get_user_model().objects.create_user(
            username="question-view-other",
            password="test-password",
        )
        self.course = Course.objects.create(
            owner=self.user,
            name="統計學",
            code="STAT201",
        )
        self.chapter = learning_models.Chapter.objects.create(
            course=self.course,
            name="估計",
            order=1,
        )
        self.question = learning_models.Question.objects.create(
            chapter=self.chapter,
            title="估計量",
            content="原始題目文字",
        )
        self.private_directory = TemporaryDirectory()
        self.private_storage = FileSystemStorage(location=self.private_directory.name)
        self.image_field = learning_models.QuestionImage._meta.get_field("image")
        self.original_storage = self.image_field.storage
        self.image_field.storage = self.private_storage
        self.addCleanup(self.private_directory.cleanup)
        self.addCleanup(setattr, self.image_field, "storage", self.original_storage)

    def test_owner_can_create_text_only_and_image_only_questions(self):
        self.client.force_login(self.user)
        create_url = reverse("learning:question-create", args=[self.chapter.id])

        text_response = self.client.post(
            create_url,
            {"title": "中位數", "content": "求中位數"},
        )
        image_response = self.client.post(
            create_url,
            {"images": [question_image_upload("PNG", "screenshot.png")]},
        )

        self.assertEqual(text_response.status_code, 302)
        self.assertEqual(image_response.status_code, 302)
        image_question = learning_models.Question.objects.exclude(pk=self.question.pk).get(
            title=""
        )
        self.assertEqual(image_question.images.count(), 1)
        self.assertRedirects(
            image_response,
            reverse("learning:question-detail", args=[image_question.id]),
        )

    def test_owner_can_edit_text_without_removing_existing_images(self):
        image = learning_models.QuestionImage.objects.create(
            question=self.question,
            image=question_image_upload("PNG", "original.png"),
        )
        self.client.force_login(self.user)
        update_url = reverse("learning:question-edit", args=[self.question.id])

        response = self.client.post(
            update_url,
            {
                "title": "更新後的估計量",
                "content": "更新後題目文字",
                "error_reason": "",
            },
        )

        self.question.refresh_from_db()
        self.assertRedirects(
            response,
            reverse("learning:question-detail", args=[self.question.id]),
        )
        self.assertEqual(self.question.title, "更新後的估計量")
        self.assertEqual(list(self.question.images.values_list("pk", flat=True)), [image.pk])

    def test_other_user_cannot_view_edit_or_delete_a_question(self):
        self.client.force_login(self.other_user)
        detail_url = reverse("learning:question-detail", args=[self.question.id])
        edit_url = reverse("learning:question-edit", args=[self.question.id])
        delete_url = reverse("learning:question-delete", args=[self.question.id])

        self.assertEqual(self.client.get(detail_url).status_code, 404)
        self.assertEqual(self.client.get(edit_url).status_code, 404)
        self.assertEqual(self.client.post(delete_url).status_code, 404)
        self.assertTrue(learning_models.Question.objects.filter(pk=self.question.pk).exists())

    def test_owner_can_view_and_delete_a_question(self):
        self.client.force_login(self.user)
        detail_url = reverse("learning:question-detail", args=[self.question.id])
        delete_url = reverse("learning:question-delete", args=[self.question.id])

        detail_response = self.client.get(detail_url)
        delete_response = self.client.post(delete_url)

        self.assertContains(detail_response, "估計量")
        self.assertRedirects(
            delete_response,
            reverse("learning:course-detail", args=[self.course.id]),
        )
        self.assertFalse(learning_models.Question.objects.filter(pk=self.question.pk).exists())

    def test_guest_is_redirected_away_from_question_management_routes(self):
        detail_url = reverse("learning:question-detail", args=[self.question.id])
        edit_url = reverse("learning:question-edit", args=[self.question.id])
        delete_url = reverse("learning:question-delete", args=[self.question.id])

        self.assertEqual(self.client.get(detail_url).status_code, 302)
        self.assertEqual(self.client.get(edit_url).status_code, 302)
        self.assertEqual(self.client.post(delete_url).status_code, 302)

    def test_owner_reads_images_only_through_the_protected_application_route(self):
        image = learning_models.QuestionImage.objects.create(
            question=self.question,
            image=question_image_upload("PNG", "private-screenshot.png"),
        )
        self.client.force_login(self.user)
        image_url = reverse("learning:question-image", args=[image.id])

        detail_response = self.client.get(
            reverse("learning:question-detail", args=[self.question.id])
        )
        image_response = self.client.get(image_url)

        self.assertContains(detail_response, image_url)
        self.assertNotContains(detail_response, image.image.name)
        self.assertEqual(image_response.status_code, 200)
        self.assertEqual(image_response["Content-Type"], "image/png")
        self.assertTrue(b"\x89PNG" in b"".join(image_response.streaming_content))

    def test_guest_and_other_user_do_not_receive_private_image_content(self):
        image = learning_models.QuestionImage.objects.create(
            question=self.question,
            image=question_image_upload("PNG", "private-screenshot.png"),
        )
        image_url = reverse("learning:question-image", args=[image.id])

        self.client.force_login(self.other_user)
        other_response = self.client.get(image_url)
        self.client.logout()
        guest_response = self.client.get(image_url)

        self.assertEqual(other_response.status_code, 404)
        self.assertEqual(guest_response.status_code, 302)

    def test_owner_deletes_one_image_without_affecting_the_others(self):
        first_image = learning_models.QuestionImage.objects.create(
            question=self.question,
            image=question_image_upload("PNG", "first.png"),
            sort_order=0,
        )
        middle_image = learning_models.QuestionImage.objects.create(
            question=self.question,
            image=question_image_upload("PNG", "middle.png"),
            sort_order=1,
        )
        third_image = learning_models.QuestionImage.objects.create(
            question=self.question,
            image=question_image_upload("PNG", "third.png"),
            sort_order=2,
        )
        self.client.force_login(self.user)

        response = self.client.post(
            reverse(
                "learning:question-image-delete",
                args=[self.question.id, middle_image.id],
            )
        )

        self.assertRedirects(
            response,
            reverse("learning:question-detail", args=[self.question.id]),
        )
        self.assertEqual(
            list(self.question.images.values_list("pk", flat=True)),
            [first_image.pk, third_image.pk],
        )

    def test_other_user_cannot_delete_one_of_the_owners_images(self):
        image = learning_models.QuestionImage.objects.create(
            question=self.question,
            image=question_image_upload("PNG", "private.png"),
        )
        self.client.force_login(self.other_user)

        response = self.client.post(
            reverse(
                "learning:question-image-delete",
                args=[self.question.id, image.id],
            )
        )

        self.assertEqual(response.status_code, 404)
        self.assertTrue(learning_models.QuestionImage.objects.filter(pk=image.pk).exists())


class AttemptViewTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="attempt-owner",
            password="test-password",
        )
        self.other_user = get_user_model().objects.create_user(
            username="attempt-other",
            password="test-password",
        )
        course = Course.objects.create(owner=self.user, name="微積分", code="CAL101")
        chapter = learning_models.Chapter.objects.create(
            course=course,
            name="極限",
            order=1,
        )
        self.question = learning_models.Question.objects.create(
            chapter=chapter,
            title="洛必達法則",
        )

    def test_owner_adds_three_attempts_without_overwriting_history(self):
        self.client.force_login(self.user)
        create_url = reverse("learning:attempt-create", args=[self.question.id])
        submissions = (
            {"is_correct": "False", "confidence": "unfamiliar", "note": "第一次卡住"},
            {"is_correct": "True", "confidence": "ordinary", "note": "第二次答對"},
            {"is_correct": "True", "confidence": "familiar", "note": "第三次熟悉"},
        )

        for submission in submissions:
            response = self.client.post(create_url, submission)
            self.assertRedirects(
                response,
                reverse("learning:question-detail", args=[self.question.id]),
            )

        attempts = list(self.question.attempts.all())
        self.assertEqual(len(attempts), 3)
        self.assertEqual({attempt.note for attempt in attempts}, {item["note"] for item in submissions})
        self.assertEqual(
            learning_models.Attempt.objects.filter(question=self.question).count(),
            3,
        )

    def test_other_user_cannot_manage_the_owners_attempt(self):
        attempt = learning_models.Attempt.objects.create(
            question=self.question,
            user=self.user,
            is_correct=False,
            note="自己的紀錄",
        )
        self.client.force_login(self.other_user)

        create_response = self.client.post(
            reverse("learning:attempt-create", args=[self.question.id]),
            {"is_correct": "True", "note": "不應寫入"},
        )
        edit_response = self.client.get(
            reverse("learning:attempt-edit", args=[self.question.id, attempt.id])
        )
        delete_response = self.client.post(
            reverse("learning:attempt-delete", args=[self.question.id, attempt.id])
        )

        self.assertEqual(create_response.status_code, 404)
        self.assertEqual(edit_response.status_code, 404)
        self.assertEqual(delete_response.status_code, 404)
        self.assertEqual(
            learning_models.Attempt.objects.get(pk=attempt.pk).note,
            "自己的紀錄",
        )

    def test_owner_can_edit_and_delete_an_attempt(self):
        attempt = learning_models.Attempt.objects.create(
            question=self.question,
            user=self.user,
            is_correct=False,
            confidence="unfamiliar",
            note="舊心得",
        )
        self.client.force_login(self.user)
        edit_url = reverse("learning:attempt-edit", args=[self.question.id, attempt.id])
        delete_url = reverse("learning:attempt-delete", args=[self.question.id, attempt.id])

        edit_response = self.client.post(
            edit_url,
            {"is_correct": "True", "confidence": "familiar", "note": "更新後心得"},
        )
        attempt.refresh_from_db()
        delete_response = self.client.post(delete_url)

        self.assertRedirects(
            edit_response,
            reverse("learning:question-detail", args=[self.question.id]),
        )
        self.assertTrue(attempt.is_correct)
        self.assertEqual(attempt.confidence, "familiar")
        self.assertEqual(attempt.note, "更新後心得")
        self.assertRedirects(
            delete_response,
            reverse("learning:question-detail", args=[self.question.id]),
        )
        self.assertFalse(learning_models.Attempt.objects.filter(pk=attempt.pk).exists())


class StudyTaskFormTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="study-form-owner",
            password="test-password",
        )
        self.other_user = get_user_model().objects.create_user(
            username="study-form-other",
            password="test-password",
        )
        self.owned_course = Course.objects.create(
            owner=self.user,
            name="專業課",
            code="MAJOR101",
        )
        self.other_course = Course.objects.create(
            owner=self.other_user,
            name="他人的課程",
            code="OTHER101",
        )

    def test_form_exposes_only_the_owners_courses(self):
        from . import forms as learning_forms

        self.assertTrue(hasattr(learning_forms, "StudyTaskForm"))
        form = learning_forms.StudyTaskForm(owner=self.user)

        self.assertEqual(
            list(form.fields["course"].queryset),
            [self.owned_course],
        )
        self.assertEqual(
            list(form.fields),
            [
                "scheduled_date",
                "title",
                "repeat_mode",
                "repeat_weekdays",
                "repeat_until",
                "category",
                "course",
                "notes",
            ],
        )
        self.assertEqual(form.fields["title"].label, "事項")
        self.assertEqual(form.fields["category"].label, "分類")
        self.assertEqual(form.fields["course"].label, "關聯課程（選填）")
        self.assertFalse(form.fields["course"].required)
        self.assertEqual(form.fields["repeat_mode"].initial, "none")

    def test_weekly_recurrence_requires_weekdays_and_an_end_date(self):
        from . import forms as learning_forms

        form = learning_forms.StudyTaskForm(
            data={
                "scheduled_date": "2026-11-26",
                "title": "固定複習",
                "category": "study",
                "repeat_mode": "weekly",
            },
            owner=self.user,
        )

        self.assertFalse(form.is_valid())
        self.assertIn("repeat_weekdays", form.errors)
        self.assertIn("repeat_until", form.errors)

    def test_weekly_recurrence_rejects_invalid_range_and_more_than_366_items(self):
        from . import forms as learning_forms

        invalid_range = learning_forms.StudyTaskForm(
            data={
                "scheduled_date": "2026-11-26",
                "title": "固定複習",
                "category": "study",
                "repeat_mode": "weekly",
                "repeat_weekdays": ["1"],
                "repeat_until": "2026-11-25",
            },
            owner=self.user,
        )
        too_many = learning_forms.StudyTaskForm(
            data={
                "scheduled_date": "2026-01-01",
                "title": "每天事項",
                "category": "general",
                "repeat_mode": "weekly",
                "repeat_weekdays": ["0", "1", "2", "3", "4", "5", "6"],
                "repeat_until": "2027-01-02",
            },
            owner=self.user,
        )

        self.assertFalse(invalid_range.is_valid())
        self.assertIn("repeat_until", invalid_range.errors)
        self.assertFalse(too_many.is_valid())
        self.assertIn("repeat_until", too_many.errors)

    def test_weekly_recurrence_requires_a_matching_date_in_its_range(self):
        from . import forms as learning_forms

        form = learning_forms.StudyTaskForm(
            data={
                "scheduled_date": "2026-11-26",
                "title": "固定複習",
                "category": "study",
                "repeat_mode": "weekly",
                "repeat_weekdays": ["1"],
                "repeat_until": "2026-11-26",
            },
            owner=self.user,
        )

        self.assertFalse(form.is_valid())
        self.assertIn("repeat_until", form.errors)

    def test_form_saves_a_course_less_task_with_the_selected_category(self):
        from . import forms as learning_forms

        form = learning_forms.StudyTaskForm(
            data={
                "scheduled_date": "2026-12-08",
                "title": "看醫生",
                "category": "life",
                "notes": "下午三點",
            },
            owner=self.user,
        )

        self.assertTrue(form.is_valid())
        task = form.save(commit=False)
        self.assertEqual(task.category, "life")
        self.assertIsNone(task.course)

    def test_form_rejects_another_users_course_and_preserves_bound_values(self):
        from . import forms as learning_forms

        self.assertTrue(hasattr(learning_forms, "StudyTaskForm"))
        form = learning_forms.StudyTaskForm(
            data={
                "scheduled_date": "2026-12-08",
                "title": "閱讀第二章",
                "course": self.other_course.id,
                "notes": "保留這段備註",
            },
            owner=self.user,
        )

        self.assertFalse(form.is_valid())
        self.assertIn("course", form.errors)
        self.assertEqual(form.data["title"], "閱讀第二章")
        self.assertEqual(form.data["notes"], "保留這段備註")

    def test_form_rejects_blank_and_overlength_titles(self):
        from . import forms as learning_forms

        self.assertTrue(hasattr(learning_forms, "StudyTaskForm"))
        for title in ("", "x" * 121):
            with self.subTest(title=title):
                form = learning_forms.StudyTaskForm(
                    data={
                        "scheduled_date": "2026-12-08",
                        "title": title,
                    },
                    owner=self.user,
                )

                self.assertFalse(form.is_valid())
                self.assertIn("title", form.errors)

    def test_form_requires_an_owner(self):
        from . import forms as learning_forms

        self.assertTrue(hasattr(learning_forms, "StudyTaskForm"))
        with self.assertRaises(TypeError):
            learning_forms.StudyTaskForm()


class StudyCalendarViewTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="calendar-owner",
            password="test-password",
        )
        self.other_user = get_user_model().objects.create_user(
            username="calendar-other-user",
            password="test-password",
        )
        self.url = reverse("learning:study-calendar")

    def test_month_shows_only_the_requesting_users_tasks_and_adjacent_months(self):
        study_task = learning_models.StudyTask
        study_task.objects.create(
            owner=self.user,
            scheduled_date=date(2026, 12, 8),
            title="閱讀第二章",
        )
        study_task.objects.create(
            owner=self.other_user,
            scheduled_date=date(2026, 12, 8),
            title="他人的安排",
        )
        self.client.force_login(self.user)

        response = self.client.get(self.url, {"month": "2026-12"})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "閱讀第二章")
        self.assertNotContains(response, "他人的安排")
        self.assertContains(response, f"{self.url}?month=2026-11")
        self.assertContains(response, f"{self.url}?month=2027-01")

    def test_invalid_month_renders_the_current_month(self):
        self.client.force_login(self.user)

        response = self.client.get(self.url, {"month": "not-a-month"})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["display_month"], date.today().replace(day=1))

    def test_calendar_uses_general_planner_copy_and_date_specific_create_links(self):
        self.client.force_login(self.user)
        create_url = reverse("learning:study-task-create")

        response = self.client.get(self.url, {"month": "2026-11"})

        self.assertContains(response, "我的行事曆")
        self.assertContains(response, "把課程、考試、報告與生活提醒安排進行事曆。")
        self.assertContains(response, f"{create_url}?date={date.today():%Y-%m-%d}")
        self.assertContains(response, f"{create_url}?date=2026-11-26")

    def test_calendar_marks_today_and_provides_a_return_to_current_month_control(self):
        self.client.force_login(self.user)

        today_response = self.client.get(self.url)
        today_cell = next(
            cell
            for week in today_response.context["calendar_weeks"]
            for cell in week
            if cell["date"] == date.today()
        )
        self.assertTrue(today_cell["is_today"])

        other_month = date.today().replace(day=1) - timedelta(days=1)
        response = self.client.get(self.url, {"month": other_month.strftime("%Y-%m")})
        self.assertContains(response, f"{self.url}?month={date.today():%Y-%m}")

    def test_calendar_renders_muted_category_and_completed_states(self):
        categories = {
            "general": "一般事項",
            "study": "讀書／複習",
            "exam": "考試",
            "assignment": "作業／報告",
            "life": "生活提醒",
        }
        for category, label in categories.items():
            learning_models.StudyTask.objects.create(
                owner=self.user,
                scheduled_date=date(2026, 11, 26),
                title=f"{label}事項",
                category=category,
                is_completed=category == "exam",
            )
        self.client.force_login(self.user)

        response = self.client.get(self.url, {"month": "2026-11"})

        for category, label in categories.items():
            self.assertContains(response, f"study-calendar__task--{category}")
            self.assertContains(response, label)
        self.assertContains(response, "study-calendar__task--completed")

    def test_calendar_uses_state_specific_text_task_actions(self):
        learning_models.StudyTask.objects.create(
            owner=self.user,
            scheduled_date=date(2026, 11, 26),
            title="未完成事項",
        )
        learning_models.StudyTask.objects.create(
            owner=self.user,
            scheduled_date=date(2026, 11, 26),
            title="已完成事項",
            is_completed=True,
        )
        self.client.force_login(self.user)

        response = self.client.get(self.url, {"month": "2026-11"})

        self.assertContains(response, 'aria-label="完成「未完成事項」"')
        self.assertContains(response, 'aria-label="刪除「未完成事項」"')
        self.assertContains(response, ">完成<")
        self.assertContains(response, 'aria-label="標記「已完成事項」為未完成"')
        self.assertContains(response, 'aria-label="刪除「已完成事項」"')
        self.assertContains(response, ">取消完成<")

    def test_calendar_requires_login(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("account_login"), response["Location"])


class StudyTaskCrudViewTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="task-crud-owner",
            password="test-password",
        )
        self.other_user = get_user_model().objects.create_user(
            username="task-crud-other",
            password="test-password",
        )
        self.course = Course.objects.create(
            owner=self.user,
            name="專業課",
            code="MAJOR201",
        )
        self.other_course = Course.objects.create(
            owner=self.other_user,
            name="其他人的專業課",
            code="OTHER201",
        )
        self.create_url = reverse("learning:study-task-create")

    def test_create_task_for_owned_course_redirects_to_its_month(self):
        self.client.force_login(self.user)

        response = self.client.post(
            self.create_url,
            {
                "scheduled_date": "2026-12-08",
                "title": "閱讀第二章",
                "category": "study",
                "course": self.course.id,
                "notes": "先整理觀念",
            },
        )

        self.assertRedirects(
            response,
            f"{reverse('learning:study-calendar')}?month=2026-12",
        )
        task = learning_models.StudyTask.objects.get(title="閱讀第二章")
        self.assertEqual(task.owner, self.user)
        self.assertEqual(task.course, self.course)
        self.assertEqual(task.category, "study")

    def test_weekly_create_makes_independent_tasks_for_selected_weekdays(self):
        self.client.force_login(self.user)

        response = self.client.post(
            self.create_url,
            {
                "scheduled_date": "2026-11-26",
                "title": "數理統計複習",
                "category": "study",
                "course": self.course.id,
                "notes": "每週固定複習",
                "repeat_mode": "weekly",
                "repeat_weekdays": ["1", "3"],
                "repeat_until": "2026-12-31",
            },
        )

        self.assertRedirects(
            response,
            f"{reverse('learning:study-calendar')}?month=2026-11",
        )
        tasks = list(
            learning_models.StudyTask.objects.filter(owner=self.user).order_by(
                "scheduled_date"
            )
        )
        self.assertEqual(
            [task.scheduled_date.isoformat() for task in tasks],
            [
                "2026-11-26",
                "2026-12-01",
                "2026-12-03",
                "2026-12-08",
                "2026-12-10",
                "2026-12-15",
                "2026-12-17",
                "2026-12-22",
                "2026-12-24",
                "2026-12-29",
                "2026-12-31",
            ],
        )
        self.assertTrue(all(task.course == self.course for task in tasks))
        self.assertTrue(all(not task.is_completed for task in tasks))

        self.client.post(
            reverse("learning:study-task-toggle", args=[tasks[1].id]),
            {"return_to": "calendar"},
        )
        tasks[1].refresh_from_db()
        tasks[2].refresh_from_db()
        self.assertTrue(tasks[1].is_completed)
        self.assertFalse(tasks[2].is_completed)

    def test_weekly_create_over_366_items_creates_nothing(self):
        self.client.force_login(self.user)

        response = self.client.post(
            self.create_url,
            {
                "scheduled_date": "2026-01-01",
                "title": "每天事項",
                "category": "general",
                "repeat_mode": "weekly",
                "repeat_weekdays": ["0", "1", "2", "3", "4", "5", "6"],
                "repeat_until": "2027-01-02",
            },
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(learning_models.StudyTask.objects.count(), 0)
        self.assertIn("repeat_until", response.context["form"].errors)

    def test_invalid_foreign_course_does_not_create_a_task(self):
        self.client.force_login(self.user)

        response = self.client.post(
            self.create_url,
            {
                "scheduled_date": "2026-12-08",
                "title": "閱讀第二章",
                "category": "study",
                "course": self.other_course.id,
                "notes": "保留備註",
            },
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(learning_models.StudyTask.objects.count(), 0)
        self.assertIn("course", response.context["form"].errors)
        self.assertContains(response, "閱讀第二章", status_code=400)
        self.assertContains(response, "保留備註", status_code=400)

    def test_owner_can_edit_task_but_another_user_gets_404(self):
        task = learning_models.StudyTask.objects.create(
            owner=self.user,
            scheduled_date=date(2026, 12, 8),
            title="舊標題",
        )
        edit_url = reverse("learning:study-task-edit", args=[task.id])

        self.client.force_login(self.other_user)
        self.assertEqual(self.client.get(edit_url).status_code, 404)

        self.client.force_login(self.user)
        response = self.client.post(
            edit_url,
            {
                "scheduled_date": "2026-11-04",
                "title": "新標題",
                "category": "life",
                "course": "",
                "notes": "改過的備註",
            },
        )

        self.assertRedirects(
            response,
            f"{reverse('learning:study-calendar')}?month=2026-11",
        )
        task.refresh_from_db()
        self.assertEqual(task.title, "新標題")
        self.assertEqual(task.category, "life")
        self.assertEqual(task.notes, "改過的備註")

    def test_create_form_prefills_valid_date_and_falls_back_for_invalid_date(self):
        self.client.force_login(self.user)

        dated_response = self.client.get(self.create_url, {"date": "2026-12-08"})
        invalid_response = self.client.get(self.create_url, {"date": "not-a-date"})

        self.assertEqual(
            dated_response.context["form"].initial["scheduled_date"],
            date(2026, 12, 8),
        )
        self.assertEqual(
            invalid_response.context["form"].initial["scheduled_date"],
            date.today(),
        )

    def test_create_form_renders_its_selected_and_today_dates_in_the_html_input(self):
        self.client.force_login(self.user)

        selected_response = self.client.get(self.create_url, {"date": "2026-11-26"})
        today_response = self.client.get(self.create_url)

        self.assertRegex(
            selected_response.content.decode(),
            r'<input(?=[^>]*type="date")(?=[^>]*name="scheduled_date")(?=[^>]*value="2026-11-26")[^>]*>',
        )
        self.assertRegex(
            today_response.content.decode(),
            rf'<input(?=[^>]*type="date")(?=[^>]*name="scheduled_date")(?=[^>]*value="{date.today():%Y-%m-%d}")[^>]*>',
        )


class StudyTaskActionViewTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="task-action-owner",
            password="test-password",
        )
        self.other_user = get_user_model().objects.create_user(
            username="task-action-other",
            password="test-password",
        )
        self.task = learning_models.StudyTask.objects.create(
            owner=self.user,
            scheduled_date=date(2026, 12, 8),
            title="閱讀第二章",
        )
        self.toggle_url = reverse("learning:study-task-toggle", args=[self.task.id])
        self.delete_url = reverse("learning:study-task-delete", args=[self.task.id])

    def test_owner_can_toggle_and_delete_a_task_with_post_requests(self):
        self.client.force_login(self.user)

        self.assertEqual(self.client.get(self.toggle_url).status_code, 405)
        toggle_response = self.client.post(self.toggle_url)
        self.assertRedirects(
            toggle_response,
            f"{reverse('learning:study-calendar')}?month=2026-12",
        )
        self.task.refresh_from_db()
        self.assertTrue(self.task.is_completed)

        delete_response = self.client.post(self.delete_url)
        self.assertRedirects(
            delete_response,
            f"{reverse('learning:study-calendar')}?month=2026-12",
        )
        self.assertFalse(learning_models.StudyTask.objects.filter(id=self.task.id).exists())

    def test_toggle_uses_only_the_fixed_overview_return_target(self):
        self.client.force_login(self.user)

        overview_response = self.client.post(
            self.toggle_url,
            {"return_to": "overview"},
        )
        self.assertRedirects(overview_response, reverse("core:overview"))
        self.task.refresh_from_db()
        self.assertTrue(self.task.is_completed)

        unknown_response = self.client.post(
            self.toggle_url,
            {"return_to": "https://example.invalid/redirect"},
        )
        self.assertRedirects(
            unknown_response,
            f"{reverse('learning:study-calendar')}?month=2026-12",
        )

    def test_other_user_cannot_toggle_or_delete_a_task(self):
        self.client.force_login(self.other_user)

        self.assertEqual(self.client.post(self.toggle_url).status_code, 404)
        self.assertEqual(self.client.post(self.delete_url).status_code, 404)
        self.task.refresh_from_db()
        self.assertFalse(self.task.is_completed)

    def test_calendar_json_toggle_returns_persisted_state_without_redirect(self):
        self.client.force_login(self.user)
        response = self.client.post(self.toggle_url, HTTP_ACCEPT="application/json")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"id": self.task.id, "is_completed": True})

    def test_calendar_json_delete_returns_deleted_id_without_redirect(self):
        self.client.force_login(self.user)

        response = self.client.post(self.delete_url, HTTP_ACCEPT="application/json")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"id": self.task.id})
        self.assertFalse(learning_models.StudyTask.objects.filter(id=self.task.id).exists())

    def test_unauthenticated_json_toggle_returns_json_401(self):
        response = self.client.post(self.toggle_url, HTTP_ACCEPT="application/json")
        self.assertEqual(response.status_code, 401)
        self.assertEqual(response.json(), {"error": "authentication_required"})

    def test_unauthenticated_json_delete_returns_json_401(self):
        response = self.client.post(self.delete_url, HTTP_ACCEPT="application/json")

        self.assertEqual(response.status_code, 401)
        self.assertEqual(response.json(), {"error": "authentication_required"})


class CourseDeletionViewTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(username="course-delete-owner", password="test-password")
        self.other_user = get_user_model().objects.create_user(username="course-delete-other", password="test-password")
        self.course = Course.objects.create(owner=self.user, name="刪除測試課程", code="DELETE101")
        self.chapter = learning_models.Chapter.objects.create(course=self.course, name="第一章", order=1)
        self.question = learning_models.Question.objects.create(chapter=self.chapter, title="錯題")
        self.setting = learning_models.CourseSetting.objects.create(course=self.course)
        self.attempt = learning_models.Attempt.objects.create(question=self.question, user=self.user, is_correct=False)
        self.task = learning_models.StudyTask.objects.create(owner=self.user, scheduled_date=date(2026, 12, 8), title="保留行程", course=self.course)

    def test_owner_confirms_course_deletion_and_keeps_linked_task(self):
        self.client.force_login(self.user)
        confirm_url = reverse("learning:course-delete-confirm", args=[self.course.id])
        delete_url = reverse("learning:course-delete", args=[self.course.id])

        response = self.client.get(confirm_url)
        self.assertContains(response, "永久刪除")
        response = self.client.post(delete_url)

        self.assertRedirects(response, reverse("learning:course-list"))
        self.assertFalse(Course.objects.filter(pk=self.course.pk).exists())
        self.assertFalse(learning_models.Chapter.objects.filter(pk=self.chapter.pk).exists())
        self.assertFalse(learning_models.Question.objects.filter(pk=self.question.pk).exists())
        self.assertFalse(learning_models.CourseSetting.objects.filter(pk=self.setting.pk).exists())
        self.assertFalse(learning_models.Attempt.objects.filter(pk=self.attempt.pk).exists())
        self.task.refresh_from_db()
        self.assertIsNone(self.task.course)

    def test_other_user_cannot_confirm_or_delete_course(self):
        self.client.force_login(self.other_user)
        confirm_url = reverse("learning:course-delete-confirm", args=[self.course.id])
        delete_url = reverse("learning:course-delete", args=[self.course.id])

        self.assertEqual(self.client.get(confirm_url).status_code, 404)
        self.assertEqual(self.client.post(delete_url).status_code, 404)
        self.assertTrue(Course.objects.filter(pk=self.course.pk).exists())


class CourseDataViewTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="course-owner",
            password="test-password",
        )
        self.other_user = get_user_model().objects.create_user(
            username="other-user",
            password="test-password",
        )
        self.url = reverse("learning:course-data")

    def create_course(self, *, owner=None, name="Mathematics", code="MATH"):
        return Course.objects.create(
            owner=owner or self.user,
            name=name,
            code=code,
        )

    def test_returns_only_the_requesting_users_filtered_second_page(self):
        for index in range(11):
            self.create_course(
                name=f"Mathematics {index}",
                code=f"M{index:03}",
            )
        self.create_course(
            owner=self.other_user,
            name="Mathematics private",
            code="PRIVATE",
        )
        self.create_course(name="History", code="HIST")

        self.client.force_login(self.user)
        response = self.client.get(
            self.url,
            {"q": "  mathematics  ", "page": 2},
        )

        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertEqual(payload["page"], 2)
        self.assertEqual(payload["page_size"], 10)
        self.assertEqual(payload["total_count"], 11)
        self.assertEqual(payload["total_pages"], 2)
        self.assertEqual(len(payload["items"]), 1)
        self.assertEqual(payload["items"][0]["name"], "Mathematics 0")
        self.assertNotIn("Mathematics private", {item["name"] for item in payload["items"]})
        self.assertEqual(
            payload["items"][0]["detail_url"],
            reverse("learning:course-detail", args=[payload["items"][0]["id"]]),
        )

    def test_returns_truthful_course_metadata_without_leaking_other_users_attempts(self):
        course = self.create_course(name="Calculus", code="MATH101")
        chapter = learning_models.Chapter.objects.create(
            course=course,
            name="Limits",
            order=1,
        )
        question = learning_models.Question.objects.create(
            chapter=chapter,
            title="Derivative",
        )
        learning_models.CourseSetting.objects.create(course=course)
        learning_models.Attempt.objects.create(
            question=question,
            user=self.user,
            attempted_at=datetime(2026, 12, 8, 9, 30, tzinfo=timezone.utc),
            is_correct=False,
        )
        learning_models.Attempt.objects.create(
            question=question,
            user=self.other_user,
            attempted_at=datetime(2026, 12, 9, 9, 30, tzinfo=timezone.utc),
            is_correct=True,
        )
        empty_course = self.create_course(name="History", code="HIST101")

        self.client.force_login(self.user)
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
        payload_by_id = {item["id"]: item for item in response.json()["items"]}
        self.assertEqual(
            payload_by_id[course.id],
            {
                "id": course.id,
                "name": "Calculus",
                "code": "MATH101",
                "owner_display_name": self.user.username,
                "detail_url": reverse("learning:course-detail", args=[course.id]),
                "chapter_count": 1,
                "question_count": 1,
                "has_learning_setting": True,
                "attempt_count": 1,
                "last_attempted_at": "2026-12-08T09:30:00Z",
                "last_attempt_is_correct": False,
            },
        )
        self.assertEqual(payload_by_id[empty_course.id]["chapter_count"], 0)
        self.assertEqual(payload_by_id[empty_course.id]["question_count"], 0)
        self.assertFalse(payload_by_id[empty_course.id]["has_learning_setting"])
        self.assertEqual(payload_by_id[empty_course.id]["attempt_count"], 0)
        self.assertIsNone(payload_by_id[empty_course.id]["last_attempted_at"])
        self.assertIsNone(payload_by_id[empty_course.id]["last_attempt_is_correct"])

    def test_rejects_invalid_page_as_json(self):
        self.client.force_login(self.user)

        response = self.client.get(self.url, {"page": "not-a-page"})

        self.assertEqual(response.status_code, 400)
        self.assertEqual(response["Content-Type"], "application/json")
        self.assertEqual(response.json()["error"], "invalid_page")

    def test_returns_json_401_to_anonymous_requests(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 401)
        self.assertEqual(response["Content-Type"], "application/json")
        self.assertEqual(response.json()["error"], "authentication_required")


@override_settings(
    CACHES={
        "default": {
            "BACKEND": "django.core.cache.backends.locmem.LocMemCache",
            "LOCATION": "course-list-cache-tests",
        },
    },
)
class CourseListCacheTests(CourseDataViewTests):
    def setUp(self):
        super().setUp()
        cache.clear()

    def test_reuses_a_cached_payload_for_the_same_user_query_and_page(self):
        self.create_course(name="Mathematics", code="MATH101")
        self.client.force_login(self.user)

        first_response = self.client.get(self.url, {"q": "math", "page": 1})

        self.assertEqual(first_response.status_code, 200)
        with patch(
            "apps.learning.views.Course.objects.filter",
            side_effect=AssertionError("second request queried Course"),
        ):
            second_response = self.client.get(
                self.url,
                {"q": "math", "page": 1},
            )

        self.assertEqual(second_response.status_code, 200)
        self.assertEqual(second_response.json(), first_response.json())

    def test_keeps_cached_results_isolated_by_user_and_search(self):
        self.create_course(name="Mathematics", code="MATH101")
        Course.objects.create(
            owner=self.other_user,
            name="English",
            code="ENG101",
        )

        self.client.force_login(self.user)
        mathematics_response = self.client.get(self.url, {"q": "math"})
        english_for_first_user = self.client.get(self.url, {"q": "english"})

        self.client.force_login(self.other_user)
        english_for_second_user = self.client.get(self.url, {"q": "english"})

        self.assertEqual(
            [item["name"] for item in mathematics_response.json()["items"]],
            ["Mathematics"],
        )
        self.assertEqual(english_for_first_user.json()["items"], [])
        self.assertEqual(
            [item["name"] for item in english_for_second_user.json()["items"]],
            ["English"],
        )

    def test_creation_invalidates_only_the_creators_cached_list(self):
        self.client.force_login(self.user)
        self.assertEqual(self.client.get(self.url).json()["items"], [])

        self.client.force_login(self.other_user)
        self.assertEqual(self.client.get(self.url).json()["items"], [])

        self.client.force_login(self.user)
        create_response = self.client.post(
            reverse("learning:course-create"),
            {"name": "Calculus", "code": "MATH101"},
        )
        refreshed_response = self.client.get(self.url)

        self.assertEqual(create_response.status_code, 302)
        self.assertEqual(
            [item["name"] for item in refreshed_response.json()["items"]],
            ["Calculus"],
        )

        self.client.force_login(self.other_user)
        with patch(
            "apps.learning.views.Course.objects.filter",
            side_effect=AssertionError("other user cache was invalidated"),
        ):
            other_response = self.client.get(self.url)

        self.assertEqual(other_response.json()["items"], [])

    def test_returns_course_data_when_cache_read_fails(self):
        self.create_course(name="Calculus", code="MATH101")
        self.client.force_login(self.user)

        with patch(
            "apps.learning.course_list_cache.cache.get",
            side_effect=ConnectionError("cache unavailable"),
        ):
            response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            [item["name"] for item in response.json()["items"]],
            ["Calculus"],
        )
        self.assertNotIn("cache unavailable", response.content.decode())

    def test_returns_course_data_when_cache_write_fails(self):
        self.create_course(name="Calculus", code="MATH101")
        self.client.force_login(self.user)

        with patch(
            "apps.learning.course_list_cache.cache.set",
            side_effect=ConnectionError("cache unavailable"),
        ):
            response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            [item["name"] for item in response.json()["items"]],
            ["Calculus"],
        )
        self.assertNotIn("cache unavailable", response.content.decode())

    def test_failed_creation_keeps_the_existing_cache_version(self):
        self.client.force_login(self.user)
        self.assertEqual(self.client.get(self.url).json()["items"], [])

        failed_creation = self.client.post(
            reverse("learning:course-create"),
            {"name": "Calculus", "code": ""},
        )

        self.assertEqual(failed_creation.status_code, 400)
        with patch(
            "apps.learning.views.Course.objects.filter",
            side_effect=AssertionError("failed creation invalidated cache"),
        ):
            response = self.client.get(self.url)

        self.assertEqual(response.json()["items"], [])

    def test_related_course_data_changes_invalidate_the_owners_cached_payload(self):
        course = self.create_course(name="Calculus", code="MATH101")
        self.client.force_login(self.user)
        self.assertEqual(self.client.get(self.url).json()["items"][0]["chapter_count"], 0)

        chapter = learning_models.Chapter.objects.create(
            course=course,
            name="Limits",
            order=1,
        )
        question = learning_models.Question.objects.create(
            chapter=chapter,
            title="Derivative",
        )
        learning_models.CourseSetting.objects.create(course=course)
        learning_models.Attempt.objects.create(
            question=question,
            user=self.user,
            is_correct=True,
        )

        refreshed_item = self.client.get(self.url).json()["items"][0]
        self.assertEqual(refreshed_item["chapter_count"], 1)
        self.assertEqual(refreshed_item["question_count"], 1)
        self.assertTrue(refreshed_item["has_learning_setting"])
        self.assertEqual(refreshed_item["attempt_count"], 1)
        self.assertTrue(refreshed_item["last_attempt_is_correct"])


@override_settings(
    STORAGES={
        "staticfiles": {
            "BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage",
        },
    },
)
class CourseListPageTests(TestCase):
    def test_page_provides_an_ajax_shell_without_server_rendered_courses(self):
        user = get_user_model().objects.create_user(
            username="course-owner",
            password="test-password",
        )
        Course.objects.create(
            owner=user,
            name="Server rendered course",
            code="SERVER",
        )
        self.client.force_login(user)

        response = self.client.get(reverse("learning:course-list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'data-course-data-url="/learning/courses/data/"')
        self.assertContains(response, "/static/final-study/js/course-list.js")
        self.assertContains(response, 'aria-busy="true"')
        self.assertContains(response, "正在載入課程")
        self.assertContains(response, 'id="course-list-error"')
        self.assertNotContains(response, "Server rendered course")

    def test_page_exposes_the_compact_workspace_controls(self):
        user = get_user_model().objects.create_user(
            username="course-workspace-owner",
            password="test-password",
        )
        self.client.force_login(user)

        response = self.client.get(reverse("learning:course-list"))

        self.assertContains(response, 'class="course-workspace"')
        self.assertContains(response, 'class="course-workspace__toolbar"')
        self.assertContains(response, reverse("learning:course-create"))
        self.assertContains(response, "＋ 新增課程")
