import os
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from django.conf import settings
from django.test import SimpleTestCase


class AvatarMediaSettingsTests(SimpleTestCase):
    def test_dev_data_directory_defaults_to_project_root_when_empty(self):
        environment = {
            **os.environ,
            "DJANGO_SECRET_KEY": "test-secret-key",
            "R2_MEDIA_ENABLED": "false",
            "STUDYTRACK_DATA_DIR": "",
        }
        result = subprocess.run(
            [
                sys.executable,
                "-c",
                "from config.settings import dev; "
                "print(dev.DATABASES['default']['NAME']); "
                "print(dev.MEDIA_ROOT); "
                "print(dev.PRIVATE_MEDIA_ROOT)",
            ],
            cwd=settings.BASE_DIR,
            env=environment,
            text=True,
            capture_output=True,
            check=False,
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            result.stdout.splitlines(),
            [
                str(settings.BASE_DIR / "db.sqlite3"),
                str(settings.BASE_DIR / "media"),
                str(settings.BASE_DIR / "private-media"),
            ],
        )

    def test_dev_data_directory_moves_database_and_local_media(self):
        with TemporaryDirectory() as temporary_directory:
            data_directory = Path(temporary_directory)
            environment = {
                **os.environ,
                "DJANGO_SECRET_KEY": "test-secret-key",
                "R2_MEDIA_ENABLED": "false",
                "STUDYTRACK_DATA_DIR": str(data_directory),
            }
            result = subprocess.run(
                [
                    sys.executable,
                    "-c",
                    "from config.settings import dev; "
                    "print(dev.DATABASES['default']['NAME']); "
                    "print(dev.MEDIA_ROOT); "
                    "print(dev.PRIVATE_MEDIA_ROOT); "
                    "print(dev.STORAGES['default']['OPTIONS']['location']); "
                    "print(dev.STORAGES['user_uploads']['OPTIONS']['location']); "
                    "print(dev.STORAGES['question_images']['OPTIONS']['location'])",
                ],
                cwd=settings.BASE_DIR,
                env=environment,
                text=True,
                capture_output=True,
                check=False,
            )

            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(
                result.stdout.splitlines(),
                [
                    str(data_directory / "db.sqlite3"),
                    str(data_directory / "media"),
                    str(data_directory / "private-media"),
                    str(data_directory / "media"),
                    str(data_directory / "media"),
                    str(data_directory / "private-media" / "question-images"),
                ],
            )

    def test_local_media_uses_the_project_media_directory_and_url(self):
        self.assertEqual(settings.MEDIA_ROOT, settings.BASE_DIR / "media")
        self.assertEqual(settings.MEDIA_URL, "/media/")

    def test_local_question_image_storage_is_private_and_outside_media_root(self):
        environment = {
            **os.environ,
            "DJANGO_SECRET_KEY": "test-secret-key",
            "R2_MEDIA_ENABLED": "false",
            "QUESTION_IMAGE_R2_BUCKET_NAME": "",
        }
        result = subprocess.run(
            [
                sys.executable,
                "-c",
                "import config.settings.base as settings; "
                "storage = settings.STORAGES['question_images']; "
                "print(storage['BACKEND']); "
                "print(storage['OPTIONS']['location']); "
                "print('base_url' in storage['OPTIONS'])",
            ],
            cwd=settings.BASE_DIR,
            env=environment,
            text=True,
            capture_output=True,
            check=False,
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            result.stdout.splitlines(),
            [
                "django.core.files.storage.FileSystemStorage",
                str(settings.BASE_DIR / "private-media" / "question-images"),
                "False",
            ],
        )

    def test_r2_mode_rejects_each_missing_required_setting_without_starting(self):
        required = (
            "R2_ACCESS_KEY_ID",
            "R2_SECRET_ACCESS_KEY",
            "R2_BUCKET_NAME",
            "R2_ENDPOINT_URL",
            "R2_PUBLIC_BASE_URL",
        )
        base_environment = {
            **os.environ,
            "DJANGO_SECRET_KEY": "test-secret-key",
            "R2_MEDIA_ENABLED": "true",
            "R2_ACCESS_KEY_ID": "access-key",
            "R2_SECRET_ACCESS_KEY": "secret-key",
            "R2_BUCKET_NAME": "avatars",
            "R2_ENDPOINT_URL": "https://account.r2.cloudflarestorage.com",
            "R2_PUBLIC_BASE_URL": "https://avatars.example.test",
        }

        for missing_setting in required:
            with self.subTest(missing_setting=missing_setting):
                environment = {**base_environment}
                # Keep an explicit empty environment value so a developer's
                # local .env cannot refill the setting in this subprocess.
                environment[missing_setting] = ""
                result = subprocess.run(
                    [sys.executable, "-c", "import config.settings.base"],
                    cwd=settings.BASE_DIR,
                    env=environment,
                    text=True,
                    capture_output=True,
                    check=False,
                )

                self.assertNotEqual(result.returncode, 0)
                self.assertIn(missing_setting, result.stderr)

    def test_r2_mode_rejects_a_missing_private_question_image_bucket(self):
        environment = {
            **os.environ,
            "DJANGO_SECRET_KEY": "test-secret-key",
            "R2_MEDIA_ENABLED": "true",
            "R2_ACCESS_KEY_ID": "access-key",
            "R2_SECRET_ACCESS_KEY": "secret-key",
            "R2_BUCKET_NAME": "avatars",
            "R2_ENDPOINT_URL": "https://account.r2.cloudflarestorage.com",
            "R2_PUBLIC_BASE_URL": "https://avatars.example.test",
            "QUESTION_IMAGE_R2_BUCKET_NAME": "",
        }
        result = subprocess.run(
            [sys.executable, "-c", "import config.settings.base"],
            cwd=settings.BASE_DIR,
            env=environment,
            text=True,
            capture_output=True,
            check=False,
        )

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("QUESTION_IMAGE_R2_BUCKET_NAME", result.stderr)

    def test_complete_r2_configuration_uses_the_public_base_url(self):
        environment = {
            **os.environ,
            "DJANGO_SECRET_KEY": "test-secret-key",
            "R2_MEDIA_ENABLED": "true",
            "R2_ACCESS_KEY_ID": "access-key",
            "R2_SECRET_ACCESS_KEY": "secret-key",
            "R2_BUCKET_NAME": "avatars",
            "R2_ENDPOINT_URL": "https://account.r2.cloudflarestorage.com",
            "R2_PUBLIC_BASE_URL": "https://avatars.example.test",
            "QUESTION_IMAGE_R2_BUCKET_NAME": "private-question-images",
        }
        result = subprocess.run(
            [
                sys.executable,
                "-c",
                "from django.core.files.storage import default_storage; "
                "import config.settings.base; "
                "print(default_storage.url('profile-avatars/1/avatar.png'))",
            ],
            cwd=settings.BASE_DIR,
            env=environment,
            text=True,
            capture_output=True,
            check=False,
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            result.stdout.strip(),
            "https://avatars.example.test/profile-avatars/1/avatar.png",
        )

    def test_complete_r2_configuration_uses_a_private_question_image_storage(self):
        environment = {
            **os.environ,
            "DJANGO_SECRET_KEY": "test-secret-key",
            "R2_MEDIA_ENABLED": "true",
            "R2_ACCESS_KEY_ID": "access-key",
            "R2_SECRET_ACCESS_KEY": "secret-key",
            "R2_BUCKET_NAME": "avatars",
            "R2_ENDPOINT_URL": "https://account.r2.cloudflarestorage.com",
            "R2_PUBLIC_BASE_URL": "https://avatars.example.test",
            "QUESTION_IMAGE_R2_BUCKET_NAME": "private-question-images",
        }
        result = subprocess.run(
            [
                sys.executable,
                "-c",
                "import config.settings.base as settings; "
                "options = settings.STORAGES['question_images']['OPTIONS']; "
                "print(settings.STORAGES['question_images']['BACKEND']); "
                "print(options['bucket_name']); "
                "print('custom_domain' in options); "
                "print(options['querystring_auth'])",
            ],
            cwd=settings.BASE_DIR,
            env=environment,
            text=True,
            capture_output=True,
            check=False,
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            result.stdout.splitlines(),
            [
                "storages.backends.s3.S3Storage",
                "private-question-images",
                "False",
                "True",
            ],
        )

