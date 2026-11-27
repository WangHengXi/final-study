from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from apps.accounts.models import UserProfile


class ProfilePageTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="profile-user",
            password="test-password",
        )
        self.profile = UserProfile.objects.create(
            user=self.user,
            display_name="小林",
            bio="準備研究所考試",
        )

    def test_profile_page_shows_only_private_profile_content(self):
        self.client.force_login(self.user)

        response = self.client.get(reverse("core:profile"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "小")
        self.assertContains(response, "小林")
        self.assertContains(response, "profile-user")
        self.assertContains(response, "準備研究所考試")
        self.assertContains(response, "你的課程、錯題、行事曆與待辦事項皆為私人")
        self.assertContains(response, reverse("core:profile-edit"))
        self.assertNotContains(response, "今日待辦")
        self.assertNotContains(response, "本週計畫")

    def test_profile_uses_username_avatar_and_omits_empty_bio(self):
        self.profile.display_name = ""
        self.profile.bio = ""
        self.profile.save()
        self.client.force_login(self.user)

        response = self.client.get(reverse("core:profile"))

        self.assertContains(response, 'data-testid="profile-avatar">p')
        self.assertContains(response, "profile-user")
        self.assertNotContains(response, 'data-testid="profile-bio"')

    def test_profile_edit_updates_display_name_and_bio(self):
        self.client.force_login(self.user)

        response = self.client.post(
            reverse("core:profile-edit"),
            {"display_name": "小林同學", "bio": "穩定準備中"},
        )

        self.assertRedirects(response, reverse("core:profile"))
        self.profile.refresh_from_db()
        self.assertEqual(self.profile.display_name, "小林同學")
        self.assertEqual(self.profile.bio, "穩定準備中")

    def test_profile_edit_rejects_an_oversized_bio(self):
        self.client.force_login(self.user)

        response = self.client.post(
            reverse("core:profile-edit"),
            {"display_name": "小林", "bio": "我" * 201},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "請確認下列欄位")
        self.profile.refresh_from_db()
        self.assertEqual(self.profile.bio, "準備研究所考試")

    def test_profile_pages_require_login(self):
        for url_name in ("core:profile", "core:profile-edit", "core:settings"):
            with self.subTest(url_name=url_name):
                response = self.client.get(reverse(url_name))
                self.assertRedirects(
                    response,
                    f"{reverse('account_login')}?next={reverse(url_name)}",
                )

    def test_private_pages_safely_create_a_missing_profile_for_the_requesting_user(self):
        user_without_profile = get_user_model().objects.create_user(
            username="missing-profile",
            password="test-password",
        )
        self.client.force_login(user_without_profile)

        response = self.client.get(reverse("core:profile"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "missing-profile")
        self.assertTrue(UserProfile.objects.filter(user=user_without_profile).exists())
        self.assertNotContains(response, "今日待辦")


class SettingsPageTests(TestCase):
    def setUp(self):
        self.user_a = get_user_model().objects.create_user(
            username="theme-a",
            password="test-password",
        )
        self.user_b = get_user_model().objects.create_user(
            username="theme-b",
            password="test-password",
        )
        UserProfile.objects.create(user=self.user_a, display_name="甲")
        UserProfile.objects.create(user=self.user_b, display_name="乙")

    def test_settings_saves_a_theme_and_keeps_it_isolated_per_user(self):
        self.client.force_login(self.user_a)
        response = self.client.post(reverse("core:settings"), {"theme": "mist-blue"})

        self.assertRedirects(response, reverse("core:settings"))
        self.user_a.profile.refresh_from_db()
        self.assertEqual(self.user_a.profile.theme, "mist-blue")
        self.assertContains(self.client.get(reverse("core:overview")), 'data-theme="mist-blue"')

        self.client.force_login(self.user_b)
        self.assertContains(self.client.get(reverse("core:overview")), 'data-theme="lavender"')

    def test_settings_lists_all_theme_cards_and_language_placeholder(self):
        self.client.force_login(self.user_a)

        response = self.client.get(reverse("core:settings"))

        for theme_name in (
            "薰衣草紫",
            "鼠尾草綠",
            "霧藍色",
            "玫瑰豆沙",
            "杏茶棕",
            "石墨灰",
            "極簡白",
        ):
            self.assertContains(response, theme_name)
        self.assertContains(response, "繁體中文（目前僅支援）")
        self.assertContains(response, "更多語言即將推出")

    def test_settings_rejects_a_tampered_theme_value(self):
        self.client.force_login(self.user_a)

        response = self.client.post(reverse("core:settings"), {"theme": "unknown-theme"})

        self.assertEqual(response.status_code, 200)
        self.user_a.profile.refresh_from_db()
        self.assertEqual(self.user_a.profile.theme, "lavender")
