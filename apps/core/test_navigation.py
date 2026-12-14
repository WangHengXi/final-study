from django.contrib.auth import get_user_model
from django.contrib.staticfiles import finders
from django.templatetags.static import static
from django.test import TestCase
from django.urls import reverse
from urllib.parse import urlencode

from apps.accounts.models import UserProfile
from apps.social.models import FriendRequest


class SharedNavigationTests(TestCase):
    def test_guest_account_page_has_shared_navigation(self):
        response = self.client.get(reverse("account_login"))

        self.assertContains(response, 'data-testid="shared-navbar"')
        self.assertContains(response, f'href="{reverse("core:home")}"')
        self.assertContains(response, f'href="{reverse("account_login")}"')
        self.assertContains(response, f'href="{reverse("account_signup")}"')

    def test_authenticated_user_without_profile_has_safe_navigation(self):
        user = get_user_model().objects.create_user(
            username="no-profile-user",
            password="test-password",
        )
        self.client.force_login(user)

        response = self.client.get(reverse("learning:course-list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'data-testid="shared-navbar"')
        self.assertContains(response, f'href="{reverse("core:home")}"')
        self.assertContains(response, "備考 Overview")
        self.assertContains(response, f'href="{reverse("learning:review-analytics")}"')
        self.assertContains(response, "複習分析")
        self.assertNotContains(response, "複習分析（即將推出）")
        self.assertContains(response, f'href="{reverse("core:overview")}"')
        self.assertContains(response, f'href="{reverse("learning:study-calendar")}"')
        self.assertContains(response, f'href="{reverse("learning:study-timer")}"')
        self.assertContains(response, f'href="{reverse("learning:study-time-review")}"')
        self.assertContains(response, f'href="{reverse("learning:course-list")}"')
        self.assertContains(response, f'href="{reverse("core:profile")}"')
        self.assertContains(response, f'href="{reverse("core:settings")}"')
        self.assertNotContains(response, "編輯個人資料")
        self.assertContains(response, "no-profile-user")
        self.assertContains(
            response,
            f'action="{reverse("account_logout")}"',
        )
        self.assertContains(response, 'name="csrfmiddlewaretoken"')

    def test_authenticated_navigation_uses_display_name_and_text_avatar(self):
        user = get_user_model().objects.create_user(
            username="account-user",
            password="test-password",
        )
        UserProfile.objects.create(user=user, display_name="小林")
        self.client.force_login(user)

        response = self.client.get(reverse("core:overview"))

        self.assertContains(response, "小林")
        self.assertContains(response, 'data-testid="account-avatar">小')
        self.assertContains(response, "我的個人頁")
        self.assertNotContains(response, "編輯個人資料")
        self.assertContains(response, "偏好設定")

    def test_main_menu_shows_study_buddies_link_and_attention_indicator(self):
        user = get_user_model().objects.create_user(username="lin", password="test-password")
        sender = get_user_model().objects.create_user(username="wangcc", password="test-password")
        self.client.force_login(user)

        response = self.client.get(reverse("core:overview"))
        self.assertContains(response, 'href="/study-buddies/"')
        self.assertNotContains(response, 'data-testid="study-buddy-attention"')

        FriendRequest.objects.create(sender=sender, recipient=user)
        response = self.client.get(reverse("core:overview"))
        self.assertContains(response, 'data-testid="study-buddy-attention"')

    def test_authenticated_navigation_uses_the_saved_avatar_image(self):
        user = get_user_model().objects.create_user(
            username="photo-account-user",
            password="test-password",
        )
        profile = UserProfile.objects.create(user=user, display_name="小林")
        profile.avatar = "profile-avatars/1/shared-avatar.png"
        profile.save(update_fields=["avatar"])
        self.client.force_login(user)

        response = self.client.get(reverse("core:overview"))
        expected_avatar_url = (
            f"{profile.avatar.url}?{urlencode({'v': profile.avatar.name})}"
        )

        self.assertContains(
            response,
            (
                'data-testid="account-avatar" '
                f'src="{expected_avatar_url}"'
            ),
        )
        self.assertNotContains(response, 'data-testid="account-avatar">小')

    def test_shared_navigation_stylesheet_is_discoverable(self):
        stylesheet = finders.find("core/navbar.css")

        self.assertIsNotNone(stylesheet)
        self.assertIn(".site-navbar__avatar--image", open(stylesheet).read())
        self.assertIn("object-fit: cover", open(stylesheet).read())

    def test_home_uses_shared_shell_without_default_navigation(self):
        response = self.client.get(reverse("core:home"))

        self.assertContains(
            response,
            f'href="{static("core/navbar.css")}"',
        )
        self.assertContains(response, "把散落的備考，")
        self.assertNotContains(response, 'data-testid="shared-navbar"')
        self.assertNotContains(response, "https://cdn.tailwindcss.com")
