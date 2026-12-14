from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import F, Q


class FriendRequest(models.Model):
    sender = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="sent_study_buddy_requests",
        verbose_name="邀請者",
    )
    recipient = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="received_study_buddy_requests",
        verbose_name="受邀者",
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="建立時間")

    class Meta:
        verbose_name = "讀書夥伴邀請"
        verbose_name_plural = "讀書夥伴邀請"
        ordering = ("-created_at",)
        constraints = [
            models.CheckConstraint(
                condition=~Q(sender=F("recipient")),
                name="study_buddy_request_different_users",
            ),
            models.UniqueConstraint(
                fields=("sender", "recipient"),
                name="unique_study_buddy_request_direction",
            ),
        ]

    def clean(self):
        super().clean()
        if self.sender_id and self.sender_id == self.recipient_id:
            raise ValidationError("不能邀請自己成為讀書夥伴。")

    def __str__(self):
        return f"{self.sender} 邀請 {self.recipient}"


class Friendship(models.Model):
    first_user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="first_study_buddy_friendships",
        verbose_name="成員一",
    )
    second_user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="second_study_buddy_friendships",
        verbose_name="成員二",
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="建立時間")

    class Meta:
        verbose_name = "讀書夥伴關係"
        verbose_name_plural = "讀書夥伴關係"
        ordering = ("-created_at",)
        constraints = [
            models.CheckConstraint(
                condition=Q(first_user__lt=F("second_user")),
                name="study_buddy_friendship_ordered_users",
            ),
            models.UniqueConstraint(
                fields=("first_user", "second_user"),
                name="unique_study_buddy_friendship",
            ),
        ]

    @classmethod
    def create_between(cls, user_a, user_b):
        if user_a.pk == user_b.pk:
            raise ValidationError("不能和自己建立讀書夥伴關係。")
        first_user, second_user = sorted((user_a, user_b), key=lambda user: user.pk)
        friendship, _ = cls.objects.get_or_create(
            first_user=first_user,
            second_user=second_user,
        )
        return friendship

    @property
    def members(self):
        return (self.first_user, self.second_user)

    def includes(self, user):
        return user.pk in (self.first_user_id, self.second_user_id)

    def clean(self):
        super().clean()
        if self.first_user_id and self.first_user_id >= self.second_user_id:
            raise ValidationError(
                "讀書夥伴關係必須依使用者識別碼排序，且成員不可相同。"
            )

    def __str__(self):
        return f"{self.first_user} 與 {self.second_user}"


class StudyBuddyActivity(models.Model):
    class ActivityType(models.TextChoices):
        STARTED_STUDYING = "started_studying", "我開始讀書了"
        STUDY_REMINDER = "study_reminder", "提醒你該讀書囉"
        COMPLETED_STUDY_BLOCK = "completed_study_block", "我完成一段讀書時間了"

    friendship = models.ForeignKey(
        Friendship,
        on_delete=models.CASCADE,
        related_name="activities",
        verbose_name="讀書夥伴關係",
    )
    sender = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="sent_study_buddy_activities",
        verbose_name="送出者",
    )
    activity_type = models.CharField(
        max_length=24,
        choices=ActivityType.choices,
        verbose_name="讀書動態",
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="建立時間")

    class Meta:
        verbose_name = "讀書夥伴動態"
        verbose_name_plural = "讀書夥伴動態"
        ordering = ("-created_at", "-pk")

    @property
    def label(self):
        return self.get_activity_type_display()

    def clean(self):
        super().clean()
        if self.friendship_id and self.sender_id and not self.friendship.includes(self.sender):
            raise ValidationError("只有讀書夥伴關係的成員可以送出動態。")

    def __str__(self):
        return f"{self.sender}｜{self.label}"


class StudyBuddyVisit(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="study_buddy_visit",
    )
    viewed_at = models.DateTimeField(auto_now=True)
