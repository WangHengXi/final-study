from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.utils import timezone
from pathlib import Path
from uuid import uuid4

from .storage import question_image_storage


def question_image_upload_path(instance, filename):
    suffix = Path(filename).suffix.lower()
    return f"question-images/{instance.question_id}/{uuid4().hex}{suffix}"

class Course(models.Model):
    name = models.CharField(
        max_length=100,
        verbose_name="課程名稱",
    )
    code = models.CharField(
        max_length=12,
        verbose_name="課程代碼",
    )
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="owned_courses",
        verbose_name="課程建立者",
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="建立時間",
    )

    class Meta:
        verbose_name = "課程"
        verbose_name_plural = "課程"
        ordering = ("-created_at",)
        constraints = [
            models.UniqueConstraint(
                fields=["owner", "code"],
                name="unique_course_code_per_owner",
            ),
        ]

    def __str__(self):
        return self.name


class StudyTask(models.Model):
    class Category(models.TextChoices):
        GENERAL = "general", "一般事項"
        STUDY = "study", "讀書／複習"
        EXAM = "exam", "考試"
        ASSIGNMENT = "assignment", "作業／報告"
        LIFE = "life", "生活提醒"

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="study_tasks",
        verbose_name="安排者",
    )
    scheduled_date = models.DateField(verbose_name="安排日期")
    title = models.CharField(max_length=120, verbose_name="讀書事項")
    category = models.CharField(
        max_length=16,
        choices=Category,
        default=Category.GENERAL,
        verbose_name="分類",
    )
    course = models.ForeignKey(
        Course,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="study_tasks",
        verbose_name="關聯課程",
    )
    notes = models.TextField(blank=True, verbose_name="備註")
    is_completed = models.BooleanField(default=False, verbose_name="已完成")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="建立時間")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="更新時間")

    class Meta:
        verbose_name = "讀書事項"
        verbose_name_plural = "讀書事項"
        ordering = ("scheduled_date", "is_completed", "created_at")

    def __str__(self):
        return self.title

    @property
    def calendar_category_code(self):
        return {
            self.Category.GENERAL: "GEN",
            self.Category.STUDY: "STD",
            self.Category.EXAM: "EXM",
            self.Category.ASSIGNMENT: "WRK",
            self.Category.LIFE: "LIF",
        }[self.category]


class StudyRecord(models.Model):
    class Mode(models.TextChoices):
        COUNT_UP = "count_up", "正向計時"
        POMODORO = "pomodoro", "番茄鐘"

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="study_records",
        verbose_name="學習者",
    )
    course = models.ForeignKey(
        Course,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="study_records",
        verbose_name="關聯課程",
    )
    mode = models.CharField(max_length=12, choices=Mode.choices, verbose_name="計時模式")
    started_at = models.DateTimeField(verbose_name="開始時間")
    ended_at = models.DateTimeField(verbose_name="結束時間")
    focus_seconds = models.PositiveIntegerField(verbose_name="讀書秒數")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="建立時間")

    class Meta:
        verbose_name = "讀書紀錄"
        verbose_name_plural = "讀書紀錄"
        ordering = ("-ended_at", "-created_at")
        indexes = [models.Index(fields=("owner", "ended_at"))]

    def __str__(self):
        return f"{self.owner}｜{self.focus_seconds // 60} 分鐘"


class ActiveStudyTimer(models.Model):
    class Mode(models.TextChoices):
        COUNT_UP = StudyRecord.Mode.COUNT_UP, "正向計時"
        POMODORO = StudyRecord.Mode.POMODORO, "番茄鐘"

    class Phase(models.TextChoices):
        FOCUS = "focus", "讀書中"
        BREAK = "break", "休息中"

    owner = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="active_study_timer",
        verbose_name="學習者",
    )
    course = models.ForeignKey(
        Course,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="active_study_timers",
        verbose_name="關聯課程",
    )
    mode = models.CharField(max_length=12, choices=Mode.choices, verbose_name="計時模式")
    phase = models.CharField(
        max_length=8,
        choices=Phase.choices,
        default=Phase.FOCUS,
        verbose_name="目前階段",
    )
    phase_started_at = models.DateTimeField(default=timezone.now, verbose_name="階段開始時間")
    focus_minutes = models.PositiveSmallIntegerField(
        null=True,
        blank=True,
        validators=[MinValueValidator(1)],
        verbose_name="讀書分鐘數",
    )
    break_minutes = models.PositiveSmallIntegerField(
        null=True,
        blank=True,
        validators=[MinValueValidator(1)],
        verbose_name="休息分鐘數",
    )
    accumulated_focus_seconds = models.PositiveIntegerField(default=0, verbose_name="已累積讀書秒數")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="建立時間")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="更新時間")

    class Meta:
        verbose_name = "進行中讀書計時"
        verbose_name_plural = "進行中讀書計時"

    def __str__(self):
        return f"{self.owner}｜{self.get_mode_display()}"


class CourseSetting(models.Model):
    course = models.OneToOneField(
        Course,
        on_delete=models.CASCADE,
        related_name="learning_setting",
        verbose_name="課程",
    )
    target_accuracy = models.PositiveSmallIntegerField(
        default=80,
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        verbose_name="目標正確率（%）",
    )
    review_interval = models.PositiveSmallIntegerField(
        default=3,
        validators=[MinValueValidator(1)],
        verbose_name="複習間隔（天）",
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="建立時間",
    )

    class Meta:
        verbose_name = "課程學習設定"
        verbose_name_plural = "課程學習設定"

    def __str__(self):
        return f"{self.course.name}的學習設定"

class Chapter(models.Model):
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="chapters",
        verbose_name="所屬課程",
    )
    name = models.CharField(
        max_length=100,
        verbose_name="章節名稱",
    )
    order = models.PositiveSmallIntegerField(
        default=1,
        verbose_name="章節順序",
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="建立時間",
    )

    class Meta:
        verbose_name = "章節"
        verbose_name_plural = "章節"
        ordering = ("order", "created_at")

    def __str__(self):
        return f"{self.course.name}｜{self.name}"

class Tag(models.Model):
    name = models.CharField(
        max_length=50,
        unique=True,
        verbose_name="標籤名稱",
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="建立時間",
    )

    class Meta:
        verbose_name = "錯題標籤"
        verbose_name_plural = "錯題標籤"
        ordering = ("name",)

    def __str__(self):
        return self.name

class Question(models.Model):
    chapter = models.ForeignKey(
        Chapter,
        on_delete=models.CASCADE,
        related_name="questions",
        verbose_name="所屬章節",
    )
    title = models.CharField(
        max_length=200,
        blank=True,
        verbose_name="題目名稱",
    )
    content = models.TextField(
        blank=True,
        verbose_name="題目內容",
    )
    error_reason = models.TextField(
        blank=True,
        verbose_name="錯誤原因",
    )
    tags = models.ManyToManyField(
        "Tag",
        related_name="questions",
        blank=True,
        verbose_name="錯題標籤",
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="建立時間",
    )

    class Meta:
        verbose_name = "錯題"
        verbose_name_plural = "錯題"
        ordering = ("-created_at",)

    def __str__(self):
        return self.title or "未命名錯題"


class QuestionImage(models.Model):
    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name="images",
        verbose_name="錯題",
    )
    image = models.ImageField(
        storage=question_image_storage,
        upload_to=question_image_upload_path,
        verbose_name="題目圖片",
    )
    caption = models.CharField(max_length=200, blank=True, verbose_name="圖片說明")
    sort_order = models.PositiveSmallIntegerField(default=0, verbose_name="圖片順序")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="建立時間")

    class Meta:
        verbose_name = "錯題圖片"
        verbose_name_plural = "錯題圖片"
        ordering = ("sort_order", "created_at")

    def __str__(self):
        return f"{self.question}｜圖片 {self.sort_order + 1}"


class Attempt(models.Model):
    class Confidence(models.TextChoices):
        UNFAMILIAR = "unfamiliar", "不熟悉"
        ORDINARY = "ordinary", "普通"
        FAMILIAR = "familiar", "熟悉"

    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name="attempts",
        verbose_name="錯題",
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="question_attempts",
        verbose_name="重做者",
    )
    attempted_at = models.DateTimeField(default=timezone.now, verbose_name="重做時間")
    is_correct = models.BooleanField(verbose_name="是否答對")
    confidence = models.CharField(
        max_length=12,
        choices=Confidence.choices,
        blank=True,
        verbose_name="熟悉程度",
    )
    note = models.TextField(blank=True, verbose_name="重做心得")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="建立時間")

    class Meta:
        verbose_name = "錯題重做紀錄"
        verbose_name_plural = "錯題重做紀錄"
        ordering = ("-attempted_at", "-created_at")
        indexes = [models.Index(fields=("question", "user", "-attempted_at"))]

    def __str__(self):
        result = "答對" if self.is_correct else "答錯"
        return f"{self.question}｜{result}"
