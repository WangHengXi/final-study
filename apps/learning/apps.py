from django.apps import AppConfig


class LearningConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.learning"
    verbose_name = "學習與錯題管理"

    def ready(self):
        from . import signals  # noqa: F401
