import os
from pathlib import Path

from .base import *

DEBUG = True

ALLOWED_HOSTS = ["test.studytrack.fun", "localhost", "127.0.0.1"]
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")

DEVELOPMENT_DATA_DIR = Path(os.environ.get("STUDYTRACK_DATA_DIR") or BASE_DIR)
MEDIA_ROOT = DEVELOPMENT_DATA_DIR / "media"
PRIVATE_MEDIA_ROOT = DEVELOPMENT_DATA_DIR / "private-media"

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": DEVELOPMENT_DATA_DIR / "db.sqlite3",
    }
}

if not R2_MEDIA_ENABLED:
    STORAGES["default"]["OPTIONS"]["location"] = MEDIA_ROOT
    STORAGES["question_images"]["OPTIONS"]["location"] = (
        PRIVATE_MEDIA_ROOT / "question-images"
    )

STORAGES["user_uploads"] = {
    "BACKEND": "django.core.files.storage.FileSystemStorage",
    "OPTIONS": {
        "location": MEDIA_ROOT,
        "base_url": MEDIA_URL,
    },
}
