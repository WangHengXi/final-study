from pathlib import Path
from uuid import uuid4

from django.conf import settings
from django.db import models


def profile_avatar_upload_path(instance, filename):
    suffix = Path(filename).suffix.lower()
    return f"profile-avatars/{instance.user_id}/{uuid4().hex}{suffix}"


class UserProfile(models.Model):
    class Language(models.TextChoices):
        TRADITIONAL_CHINESE = "zh-hant", "繁體中文"
        ENGLISH = "en", "English"

    class Theme(models.TextChoices):
        LAVENDER = "lavender", "薰衣草紫"
        SAGE = "sage", "鼠尾草綠"
        MIST_BLUE = "mist-blue", "霧藍色"
        ROSE = "rose", "玫瑰豆沙"
        APRICOT = "apricot", "杏茶棕"
        GRAPHITE = "graphite", "石墨灰"
        MINIMAL_WHITE = "minimal-white", "極簡白"

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile",
        verbose_name="使用者",
    )
    display_name = models.CharField(
        max_length=50,
        blank=True,
        verbose_name="顯示名稱",
    )
    bio = models.CharField(
        max_length=200,
        blank=True,
        verbose_name="自我介紹",
    )
    avatar = models.ImageField(
        upload_to=profile_avatar_upload_path,
        blank=True,
        verbose_name="個人頭像",
    )
    theme = models.CharField(
        max_length=20,
        choices=Theme.choices,
        default=Theme.LAVENDER,
        verbose_name="介面主題",
    )
    language = models.CharField(
        max_length=7,
        choices=Language.choices,
        default=Language.TRADITIONAL_CHINESE,
        verbose_name="介面語言",
    )

    class Meta:
        verbose_name = "使用者個人資料"
        verbose_name_plural = "使用者個人資料"

    def __str__(self):
        return self.display_name or self.user.get_username()
