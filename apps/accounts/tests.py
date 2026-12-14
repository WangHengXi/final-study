from io import BytesIO

from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile
from django.contrib.sessions.middleware import SessionMiddleware
from django.test import RequestFactory, TestCase
from PIL import Image

from allauth.account.models import EmailAddress
from allauth.socialaccount.models import SocialAccount, SocialLogin

from .forms import UserProfileForm
from .models import UserProfile
from .social_forms import SocialProfileSignupForm


def avatar_upload(image_format, filename="avatar.data"):
    image = Image.new("RGB", (8, 8), color="#82748E")
    image_bytes = BytesIO()
    image.save(image_bytes, format=image_format)
    return SimpleUploadedFile(filename, image_bytes.getvalue(), content_type="image/test")


def padded_png_upload(size):
    upload = avatar_upload("PNG", "avatar.upload")
    upload = SimpleUploadedFile(
        "avatar.upload",
        upload.read() + (b"\x00" * (size - upload.size)),
        content_type="image/png",
    )
    return upload


class UserProfilePreferenceTests(TestCase):
    def test_profile_defaults_to_lavender_theme_and_accepts_a_200_character_bio(self):
        user = get_user_model().objects.create_user(
            username="profile-default",
            password="test-password",
        )
        profile = UserProfile(user=user, bio="我" * 200)

        profile.full_clean()
        profile.save()

        self.assertEqual(profile.theme, UserProfile.Theme.LAVENDER)
        self.assertEqual(profile.language, UserProfile.Language.TRADITIONAL_CHINESE)
        self.assertEqual(profile.bio, "我" * 200)

    def test_profile_rejects_an_unsupported_interface_language(self):
        user = get_user_model().objects.create_user(
            username="profile-language-invalid",
            password="test-password",
        )
        profile = UserProfile(user=user, language="fr")

        with self.assertRaises(ValidationError) as error:
            profile.full_clean()

        self.assertIn("language", error.exception.message_dict)

    def test_profile_rejects_a_bio_longer_than_200_characters_and_unknown_theme(self):
        user = get_user_model().objects.create_user(
            username="profile-invalid",
            password="test-password",
        )
        profile = UserProfile(
            user=user,
            bio="我" * 201,
            theme="unknown-theme",
        )

        with self.assertRaises(ValidationError) as error:
            profile.full_clean()

        self.assertIn("bio", error.exception.message_dict)
        self.assertIn("theme", error.exception.message_dict)

    def test_avatar_is_optional_and_uses_a_generated_storage_name(self):
        user = get_user_model().objects.create_user(
            username="avatar-owner",
            password="test-password",
        )
        profile = UserProfile.objects.create(user=user)

        profile.full_clean()
        generated_name = profile.avatar.field.generate_filename(
            profile,
            "my-private-selfie.png",
        )

        self.assertFalse(profile.avatar)
        self.assertTrue(generated_name.startswith(f"profile-avatars/{user.pk}/"))
        self.assertTrue(generated_name.endswith(".png"))
        self.assertNotIn("my-private-selfie", generated_name)


class UserProfileAvatarFormTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="avatar-form-owner",
            password="test-password",
        )
        self.profile = UserProfile.objects.create(user=self.user)

    def make_form(self, avatar=None, remove_avatar=False):
        return UserProfileForm(
            {
                "username": self.user.username,
                "display_name": "頭像測試",
                "bio": "",
                "remove_avatar": remove_avatar,
            },
            {"avatar": avatar} if avatar else None,
            instance=self.profile,
        )

    def test_decoded_jpeg_png_and_webp_are_accepted_regardless_of_filename(self):
        expected_suffixes = {"JPEG": ".jpg", "PNG": ".png", "WEBP": ".webp"}
        for image_format in expected_suffixes:
            with self.subTest(image_format=image_format):
                form = self.make_form(avatar_upload(image_format, "not-an-image-extension.bin"))

                self.assertTrue(form.is_valid(), form.errors)
                self.assertTrue(
                    form.cleaned_data["avatar"].name.endswith(
                        expected_suffixes[image_format]
                    )
                )

    def test_unreadable_bytes_and_decoded_gif_are_rejected(self):
        unreadable = SimpleUploadedFile("avatar.png", b"not a readable image")
        gif = avatar_upload("GIF", "avatar.png")

        for upload in (unreadable, gif):
            with self.subTest(filename=upload.name):
                form = self.make_form(upload)

                self.assertFalse(form.is_valid())
                self.assertIn("avatar", form.errors)

    def test_exactly_ten_mebibytes_is_accepted_and_larger_file_is_rejected(self):
        max_size = 10 * 1024 * 1024
        within_limit = self.make_form(padded_png_upload(max_size))
        too_large = self.make_form(padded_png_upload(max_size + 1))

        self.assertTrue(within_limit.is_valid(), within_limit.errors)
        self.assertFalse(too_large.is_valid())
        self.assertIn("avatar", too_large.errors)

    def test_form_exposes_an_explicit_remove_avatar_control(self):
        form = self.make_form(remove_avatar=True)

        self.assertIn("remove_avatar", form.fields)
        self.assertTrue(form.is_valid(), form.errors)
        self.assertTrue(form.cleaned_data["remove_avatar"])


class SocialProfileSignupFormTests(TestCase):
    def request(self):
        request = RequestFactory().post("/accounts/signup/")
        SessionMiddleware(lambda request: None).process_request(request)
        request.session.save()
        return request

    def social_login(self, uid="google-1", email="lin@example.com", name="小林"):
        user = get_user_model()(email=email)
        return SocialLogin(
            user=user,
            account=SocialAccount(provider="google", uid=uid, extra_data={"name": name}),
            email_addresses=[EmailAddress(email=email, verified=True, primary=True)],
        )

    def test_social_signup_saves_the_chosen_account_and_display_names(self):
        form = SocialProfileSignupForm(
            {"username": "lin-study", "display_name": "小林"},
            sociallogin=self.social_login(),
        )

        self.assertTrue(form.is_valid(), form.errors)
        user = form.save(self.request())

        self.assertEqual(user.username, "lin-study")
        self.assertEqual(user.profile.display_name, "小林")
        self.assertTrue(SocialAccount.objects.filter(user=user, provider="google").exists())

    def test_social_signup_uses_the_google_name_only_as_an_editable_display_name_initial(self):
        form = SocialProfileSignupForm({}, sociallogin=self.social_login(name="Google 小林"))

        self.assertEqual(form.fields["display_name"].initial, "Google 小林")
        self.assertFalse(form.fields["username"].initial)

    def test_social_signup_rejects_a_taken_account_name_without_creating_records(self):
        get_user_model().objects.create_user(username="lin-study", password="test-password")
        form = SocialProfileSignupForm(
            {"username": "lin-study", "display_name": "另一位小林"},
            sociallogin=self.social_login(uid="google-2", email="other@example.com"),
        )

        self.assertFalse(form.is_valid())
        self.assertIn("username", form.errors)
        self.assertEqual(form.data["display_name"], "另一位小林")
        self.assertEqual(SocialAccount.objects.count(), 0)
        self.assertEqual(get_user_model().objects.count(), 1)
