from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.test import TestCase

from .models import UserProfile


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
        self.assertEqual(profile.bio, "我" * 200)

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
