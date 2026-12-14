from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from urllib.parse import urlencode

from django.contrib.auth import get_user_model
from django.conf import settings
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.urls import reverse
from PIL import Image

from apps.accounts.models import UserProfile


def uploaded_avatar(image_format="PNG", filename="avatar.png"):
    image = Image.new("RGB", (8, 8), color="#82748E")
    output = BytesIO()
    image.save(output, format=image_format)
    return SimpleUploadedFile(filename, output.getvalue(), content_type="image/test")


class ProfilePageTests(TestCase):
    def setUp(self):
        self.media_directory = TemporaryDirectory()
        self.addCleanup(self.media_directory.cleanup)
        storage_settings = {
            **settings.STORAGES,
            "default": {
                "BACKEND": "django.core.files.storage.FileSystemStorage",
                "OPTIONS": {
                    "location": Path(self.media_directory.name),
                    "base_url": "/media/",
                },
            },
        }
        settings_override = self.settings(
            MEDIA_ROOT=Path(self.media_directory.name),
            MEDIA_URL="/media/",
            STORAGES=storage_settings,
        )
        settings_override.enable()
        self.addCleanup(settings_override.disable)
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
        self.assertContains(response, "@profile-user")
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
            {"username": "profile-user", "display_name": "小林同學", "bio": "穩定準備中"},
        )

        self.assertRedirects(response, reverse("core:profile"))
        self.profile.refresh_from_db()
        self.assertEqual(self.profile.display_name, "小林同學")
        self.assertEqual(self.profile.bio, "穩定準備中")

    def test_profile_edit_updates_account_name_and_display_name(self):
        self.client.force_login(self.user)

        response = self.client.post(
            reverse("core:profile-edit"),
            {"username": "lin-study", "display_name": "小林同學", "bio": "穩定準備中"},
        )

        self.assertRedirects(response, reverse("core:profile"))
        self.user.refresh_from_db()
        self.profile.refresh_from_db()
        self.assertEqual(self.user.username, "lin-study")
        self.assertEqual(self.profile.display_name, "小林同學")

    def test_profile_edit_rejects_an_account_name_used_by_another_user(self):
        other_user = get_user_model().objects.create_user(
            username="taken-name", password="test-password"
        )
        other_profile = UserProfile.objects.create(user=other_user, display_name="另一位使用者")
        self.client.force_login(self.user)

        response = self.client.post(
            reverse("core:profile-edit"),
            {"username": "taken-name", "display_name": "改過的名稱", "bio": "改過的介紹"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "這個帳號名稱已被使用")
        self.user.refresh_from_db()
        self.profile.refresh_from_db()
        other_profile.refresh_from_db()
        self.assertEqual(self.user.username, "profile-user")
        self.assertEqual(self.profile.display_name, "小林")
        self.assertEqual(self.profile.bio, "準備研究所考試")
        self.assertEqual(other_profile.display_name, "另一位使用者")

    def test_profile_edit_bio_only_preserves_avatar_and_renders_its_versioned_url_everywhere(self):
        self.profile.avatar.save("avatar.png", uploaded_avatar("PNG"), save=True)
        old_name = self.profile.avatar.name
        expected_avatar_url = f"{self.profile.avatar.url}?{urlencode({'v': old_name})}"
        self.client.force_login(self.user)

        response = self.client.post(
            reverse("core:profile-edit"),
            {"username": "profile-user", "display_name": "小林", "bio": "我要去清大工工所"},
        )

        self.assertRedirects(response, reverse("core:profile"))
        self.profile.refresh_from_db()
        self.assertEqual(self.profile.avatar.name, old_name)
        self.assertTrue(self.profile.avatar.storage.exists(old_name))
        self.assertEqual(self.profile.bio, "我要去清大工工所")
        for url_name in ("core:profile", "core:profile-edit", "core:overview"):
            with self.subTest(url_name=url_name):
                self.assertContains(
                    self.client.get(reverse(url_name)),
                    expected_avatar_url,
                )

    def test_profile_and_edit_page_render_the_saved_avatar_image(self):
        self.profile.avatar.save("avatar.png", uploaded_avatar("PNG"), save=True)
        self.client.force_login(self.user)

        profile_response = self.client.get(reverse("core:profile"))
        edit_response = self.client.get(reverse("core:profile-edit"))

        self.assertContains(profile_response, self.profile.avatar.url)
        self.assertContains(edit_response, self.profile.avatar.url)
        self.assertContains(edit_response, 'enctype="multipart/form-data"')
        self.assertContains(edit_response, "更換照片")
        self.assertContains(edit_response, "移除目前照片")
        self.assertContains(edit_response, "目前使用中的頭像")
        self.assertContains(edit_response, "帳號名稱")
        self.assertContains(edit_response, "顯示名稱")

    def test_profile_edit_without_an_avatar_shows_the_text_preview_and_upload_action(self):
        self.client.force_login(self.user)

        response = self.client.get(reverse("core:profile-edit"))

        self.assertContains(response, 'data-testid="profile-edit-avatar">小')
        self.assertContains(response, "上傳照片")
        self.assertNotContains(response, "移除目前照片")

    def test_profile_edit_rejects_an_oversized_bio(self):
        self.client.force_login(self.user)

        response = self.client.post(
            reverse("core:profile-edit"),
            {"username": "profile-user", "display_name": "小林", "bio": "我" * 201},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "請確認下列欄位")
        self.profile.refresh_from_db()
        self.assertEqual(self.profile.bio, "準備研究所考試")

    def test_profile_edit_uploads_an_avatar_and_redirects_to_profile(self):
        self.client.force_login(self.user)

        response = self.client.post(
            reverse("core:profile-edit"),
            {
                "username": "profile-user",
                "display_name": "小林",
                "bio": "準備研究所考試",
                "avatar": uploaded_avatar("PNG", "avatar.bin"),
            },
        )

        self.assertRedirects(response, reverse("core:profile"))
        self.profile.refresh_from_db()
        self.assertTrue(self.profile.avatar.name.startswith(f"profile-avatars/{self.user.pk}/"))
        self.assertTrue(self.profile.avatar.storage.exists(self.profile.avatar.name))

    def test_profile_edit_replaces_an_avatar_and_deletes_the_old_object(self):
        self.client.force_login(self.user)
        self.client.post(
            reverse("core:profile-edit"),
            {"username": "profile-user", "display_name": "小林", "bio": "", "avatar": uploaded_avatar("PNG")},
        )
        self.profile.refresh_from_db()
        old_name = self.profile.avatar.name

        with self.captureOnCommitCallbacks(execute=True):
            response = self.client.post(
                reverse("core:profile-edit"),
                {"username": "profile-user", "display_name": "小林", "bio": "", "avatar": uploaded_avatar("WEBP")},
            )

        self.assertRedirects(response, reverse("core:profile"))
        self.profile.refresh_from_db()
        self.assertNotEqual(self.profile.avatar.name, old_name)
        self.assertFalse(self.profile.avatar.storage.exists(old_name))
        self.assertTrue(self.profile.avatar.storage.exists(self.profile.avatar.name))
        expected_avatar_url = (
            f"{self.profile.avatar.url}?{urlencode({'v': self.profile.avatar.name})}"
        )
        for url_name in ("core:profile", "core:profile-edit", "core:overview"):
            with self.subTest(url_name=url_name):
                self.assertContains(
                    self.client.get(reverse(url_name)), expected_avatar_url
                )

    def test_profile_edit_removes_an_avatar_and_restores_text_fallback(self):
        self.client.force_login(self.user)
        self.client.post(
            reverse("core:profile-edit"),
            {"username": "profile-user", "display_name": "小林", "bio": "", "avatar": uploaded_avatar("PNG")},
        )
        self.profile.refresh_from_db()
        old_name = self.profile.avatar.name

        with self.captureOnCommitCallbacks(execute=True):
            response = self.client.post(
                reverse("core:profile-edit"),
                {"username": "profile-user", "display_name": "小林", "bio": "", "remove_avatar": "on"},
            )

        self.assertRedirects(response, reverse("core:profile"))
        self.profile.refresh_from_db()
        self.assertFalse(self.profile.avatar)
        self.assertFalse(self.profile.avatar.storage.exists(old_name))
        profile_response = self.client.get(reverse("core:profile"))
        self.assertContains(profile_response, 'data-testid="profile-avatar">小')

    def test_invalid_avatar_submission_keeps_the_existing_avatar(self):
        self.client.force_login(self.user)
        self.client.post(
            reverse("core:profile-edit"),
            {"username": "profile-user", "display_name": "小林", "bio": "", "avatar": uploaded_avatar("PNG")},
        )
        self.profile.refresh_from_db()
        old_name = self.profile.avatar.name

        response = self.client.post(
            reverse("core:profile-edit"),
            {
                "username": "profile-user",
                "display_name": "小林",
                "bio": "",
                "avatar": SimpleUploadedFile("broken.png", b"not an image"),
            },
        )

        self.assertEqual(response.status_code, 200)
        self.profile.refresh_from_db()
        self.assertEqual(self.profile.avatar.name, old_name)
        self.assertTrue(self.profile.avatar.storage.exists(old_name))

    def test_avatar_storage_failure_preserves_existing_avatar_and_is_reported(self):
        self.profile.avatar.save("avatar.png", uploaded_avatar("PNG"), save=True)
        old_name = self.profile.avatar.name
        self.client.force_login(self.user)

        with (
            self.assertLogs("apps.core.views", level="ERROR"),
            patch("apps.core.views.UserProfileForm.save", side_effect=OSError("R2 unavailable")),
        ):
            response = self.client.post(
                reverse("core:profile-edit"),
                {
                    "username": "profile-user",
                    "display_name": "小林",
                    "bio": "",
                    "avatar": uploaded_avatar("WEBP"),
                },
            )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "目前無法儲存頭像，請稍後再試。")
        self.profile.refresh_from_db()
        self.assertEqual(self.profile.avatar.name, old_name)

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

    def test_settings_lists_all_theme_cards_and_language_choices(self):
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
        self.assertContains(response, "繁體中文")
        self.assertContains(response, "English")

    def test_settings_saves_language_and_uses_it_for_later_requests(self):
        self.client.force_login(self.user_a)

        response = self.client.post(reverse("core:settings"), {"language": "en"})

        self.assertRedirects(response, reverse("core:settings"))
        self.user_a.profile.refresh_from_db()
        self.assertEqual(self.user_a.profile.language, "en")
        self.assertEqual(self.client.get(reverse("core:overview"))["Content-Language"], "en")

    def test_settings_rejects_a_tampered_language_value(self):
        self.user_a.profile.language = "en"
        self.user_a.profile.save(update_fields=["language"])
        self.client.force_login(self.user_a)

        response = self.client.post(reverse("core:settings"), {"language": "fr"})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Select a valid choice")
        self.user_a.profile.refresh_from_db()
        self.assertEqual(self.user_a.profile.language, "en")

    def test_settings_rejects_a_tampered_theme_value(self):
        self.client.force_login(self.user_a)

        response = self.client.post(reverse("core:settings"), {"theme": "unknown-theme"})

        self.assertEqual(response.status_code, 200)
        self.user_a.profile.refresh_from_db()
        self.assertEqual(self.user_a.profile.theme, "lavender")
