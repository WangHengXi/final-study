from pathlib import Path

from django.conf import settings
from django.contrib.auth import get_user_model
from django.contrib.staticfiles import finders
from django.templatetags.static import static
from django.test import SimpleTestCase, TestCase
from django.urls import reverse

from apps.accounts.models import UserProfile
from apps.learning.models import Chapter, Course


class MorandiVisualThemeTests(SimpleTestCase):
    def test_shared_theme_exposes_the_default_lavender_theme_variables(self):
        theme_path = finders.find("core/studytrack-theme.css")

        self.assertIsNotNone(theme_path)
        theme_source = Path(theme_path).read_text(encoding="utf-8")

        for declaration in (
            "--theme-primary: #82748e;",
            "--theme-page-bg: #f8f6fa;",
            "--theme-soft: #eeeaf2;",
            "--theme-accent: #ead1d7;",
            "--theme-border: #ded7e4;",
            "--theme-text: #393741;",
        ):
            with self.subTest(declaration=declaration):
                self.assertIn(declaration, theme_source)

    def test_public_surface_sources_do_not_restore_retired_decorative_colors(self):
        source_paths = (
            settings.BASE_DIR / "apps/core/static/core/studytrack-theme.css",
            settings.BASE_DIR / "apps/core/static/core/navbar.css",
            settings.BASE_DIR / "static/final-study/css/home.css",
            settings.BASE_DIR / "static/final-study/css/study-calendar.css",
            settings.BASE_DIR / "apps/core/templates/core/home.html",
        )
        retired_colors = (
            "#dfbec7",
            "#dfbcc6",
            "#f0f3f0",
            "#f0e7eb",
            "#e7ece9",
        )

        for source_path in source_paths:
            source = source_path.read_text(encoding="utf-8").lower()
            for retired_color in retired_colors:
                with self.subTest(source=source_path.name, color=retired_color):
                    self.assertNotIn(retired_color, source)

    def test_course_sources_do_not_restore_retired_decorative_colors(self):
        source_paths = (
            settings.BASE_DIR / "apps/learning/templates/learning/course_form.html",
            settings.BASE_DIR / "apps/learning/templates/learning/course_list.html",
            settings.BASE_DIR / "apps/learning/templates/learning/course_detail.html",
            settings.BASE_DIR / "apps/learning/templates/learning/course_setting_form.html",
            settings.BASE_DIR / "apps/learning/templates/learning/question_form.html",
        )
        retired_colors = (
            "#dfbec7",
            "#dfbcc6",
            "#f0f3f0",
            "#f0e7eb",
            "#e7ece9",
        )

        for source_path in source_paths:
            source = source_path.read_text(encoding="utf-8").lower()
            for retired_color in retired_colors:
                with self.subTest(source=source_path.name, color=retired_color):
                    self.assertNotIn(retired_color, source)

    def test_course_validation_alerts_do_not_use_decorative_color_surfaces(self):
        source_paths = (
            settings.BASE_DIR / "apps/learning/templates/learning/course_form.html",
            settings.BASE_DIR / "apps/learning/templates/learning/course_detail.html",
        )

        for source_path in source_paths:
            source = source_path.read_text(encoding="utf-8")
            with self.subTest(source=source_path.name):
                self.assertNotIn("bg-red-50", source)
                self.assertNotIn("text-red-700", source)
                self.assertIn("theme-error", source)

    def test_general_highlights_use_theme_variables_while_task_categories_stay_fixed(self):
        home_source = (
            settings.BASE_DIR / "static/final-study/css/home.css"
        ).read_text(encoding="utf-8")
        calendar_source = (
            settings.BASE_DIR / "static/final-study/css/study-calendar.css"
        ).read_text(encoding="utf-8")

        self.assertIn("background:var(--theme-soft)", home_source)
        self.assertIn("background:var(--theme-accent)", home_source)
        for category_color in ("#756380", "#526A85", "#9A5D70", "#9A704F", "#58735D"):
            self.assertIn(category_color, home_source)
        for category_color in ("#756380", "#526A85", "#9A5D70", "#9A704F", "#58735D"):
            self.assertIn(category_color, calendar_source)

    def test_learning_workspace_styles_use_theme_roles_and_respect_reduced_motion(self):
        course_source = (
            settings.BASE_DIR / "static/final-study/css/course-list.css"
        ).read_text(encoding="utf-8")
        calendar_source = (
            settings.BASE_DIR / "static/final-study/css/study-calendar.css"
        ).read_text(encoding="utf-8")

        self.assertIn("var(--border)", course_source)
        self.assertIn("var(--surface)", course_source)
        self.assertIn("var(--primary)", course_source)
        self.assertIn("@media (prefers-reduced-motion: reduce)", course_source)
        self.assertIn("@media (prefers-reduced-motion: reduce)", calendar_source)


class MorandiVisualThemePageTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="visual-theme-user",
            password="test-password",
        )
        UserProfile.objects.create(user=self.user, display_name="視覺測試")
        self.course = Course.objects.create(
            owner=self.user,
            name="視覺測試課程",
            code="VISUAL101",
        )
        self.chapter = Chapter.objects.create(
            course=self.course,
            name="第一章",
            order=1,
        )

    def test_supported_pages_load_the_shared_visual_theme(self):
        responses = [self.client.get(reverse("core:home"))]
        self.client.force_login(self.user)
        responses.extend(
            (
                self.client.get(reverse("core:overview")),
                self.client.get(reverse("learning:study-calendar")),
                self.client.get(reverse("learning:course-list")),
                self.client.get(reverse("learning:course-create")),
                self.client.get(
                    reverse("learning:course-detail", args=[self.course.id])
                ),
                self.client.get(
                    reverse("learning:course-setting", args=[self.course.id])
                ),
                self.client.get(
                    reverse("learning:question-create", args=[self.chapter.id])
                ),
            )
        )

        for response in responses:
            with self.subTest(path=response.request["PATH_INFO"]):
                self.assertEqual(response.status_code, 200)
                self.assertContains(
                    response,
                    f'href="{static("core/studytrack-theme.css")}"',
                )

    def test_shared_shell_uses_default_and_saved_user_themes(self):
        guest_response = self.client.get(reverse("core:home"))
        self.assertContains(guest_response, 'data-theme="lavender"')

        self.user.profile.theme = "sage"
        self.user.profile.save(update_fields=["theme"])
        self.client.force_login(self.user)
        response = self.client.get(reverse("core:overview"))

        self.assertContains(response, 'data-theme="sage"')
