from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("social", "0001_initial"),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name="StudyBuddyActivity",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("activity_type", models.CharField(choices=[("started_studying", "我開始讀書了"), ("study_reminder", "提醒你該讀書囉"), ("completed_study_block", "我完成一段讀書時間了")], max_length=24, verbose_name="讀書動態")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="建立時間")),
                ("friendship", models.ForeignKey(on_delete=models.deletion.CASCADE, related_name="activities", to="social.friendship", verbose_name="讀書夥伴關係")),
                ("sender", models.ForeignKey(on_delete=models.deletion.CASCADE, related_name="sent_study_buddy_activities", to=settings.AUTH_USER_MODEL, verbose_name="送出者")),
            ],
            options={"verbose_name": "讀書夥伴動態", "verbose_name_plural": "讀書夥伴動態", "ordering": ("-created_at", "-pk")},
        ),
    ]
