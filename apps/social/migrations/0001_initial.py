from django.conf import settings
from django.db import migrations, models
from django.db.models import F, Q


class Migration(migrations.Migration):
    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name="FriendRequest",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="建立時間")),
                ("recipient", models.ForeignKey(on_delete=models.deletion.CASCADE, related_name="received_study_buddy_requests", to=settings.AUTH_USER_MODEL, verbose_name="受邀者")),
                ("sender", models.ForeignKey(on_delete=models.deletion.CASCADE, related_name="sent_study_buddy_requests", to=settings.AUTH_USER_MODEL, verbose_name="邀請者")),
            ],
            options={"verbose_name": "讀書夥伴邀請", "verbose_name_plural": "讀書夥伴邀請", "ordering": ("-created_at",)},
        ),
        migrations.CreateModel(
            name="Friendship",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="建立時間")),
                ("first_user", models.ForeignKey(on_delete=models.deletion.CASCADE, related_name="first_study_buddy_friendships", to=settings.AUTH_USER_MODEL, verbose_name="成員一")),
                ("second_user", models.ForeignKey(on_delete=models.deletion.CASCADE, related_name="second_study_buddy_friendships", to=settings.AUTH_USER_MODEL, verbose_name="成員二")),
            ],
            options={"verbose_name": "讀書夥伴關係", "verbose_name_plural": "讀書夥伴關係", "ordering": ("-created_at",)},
        ),
        migrations.AddConstraint(model_name="friendrequest", constraint=models.CheckConstraint(condition=~Q(("sender", F("recipient"))), name="study_buddy_request_different_users")),
        migrations.AddConstraint(model_name="friendrequest", constraint=models.UniqueConstraint(fields=("sender", "recipient"), name="unique_study_buddy_request_direction")),
        migrations.AddConstraint(model_name="friendship", constraint=models.CheckConstraint(condition=Q(("first_user__lt", F("second_user"))), name="study_buddy_friendship_ordered_users")),
        migrations.AddConstraint(model_name="friendship", constraint=models.UniqueConstraint(fields=("first_user", "second_user"), name="unique_study_buddy_friendship")),
    ]
