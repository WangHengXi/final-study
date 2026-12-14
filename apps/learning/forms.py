from datetime import timedelta

from django import forms
from PIL import Image, UnidentifiedImageError

from .models import ActiveStudyTimer, Attempt, Course, CourseSetting, Question, StudyTask


MAX_QUESTION_IMAGE_SIZE = 5 * 1024 * 1024
MAX_QUESTION_IMAGES = 5
ALLOWED_QUESTION_IMAGE_FORMATS = {"JPEG", "PNG", "WEBP"}
QUESTION_IMAGE_SUFFIXES = {"JPEG": ".jpg", "PNG": ".png", "WEBP": ".webp"}


class MultipleImageInput(forms.ClearableFileInput):
    allow_multiple_selected = True


class MultipleImageField(forms.FileField):
    def clean(self, data, initial=None):
        if not data:
            return []
        uploads = data if isinstance(data, (list, tuple)) else [data]
        return [super().clean(upload, initial) for upload in uploads]


class StudyTaskForm(forms.ModelForm):
    REPEAT_NONE = "none"
    REPEAT_WEEKLY = "weekly"
    MAX_REPEAT_OCCURRENCES = 366
    WEEKDAY_CHOICES = (
        ("0", "週一"),
        ("1", "週二"),
        ("2", "週三"),
        ("3", "週四"),
        ("4", "週五"),
        ("5", "週六"),
        ("6", "週日"),
    )

    repeat_mode = forms.ChoiceField(
        label="重複設定",
        choices=((REPEAT_NONE, "不重複"), (REPEAT_WEEKLY, "每週重複")),
        initial=REPEAT_NONE,
        required=False,
    )
    repeat_weekdays = forms.MultipleChoiceField(
        label="重複星期",
        choices=WEEKDAY_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        required=False,
    )
    repeat_until = forms.DateField(
        label="重複到哪一天",
        widget=forms.DateInput(attrs={"type": "date"}),
        required=False,
    )

    def __init__(self, *args, owner, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["course"].queryset = Course.objects.filter(owner=owner)
        self.fields["course"].required = False
        self.order_fields(
            [
                "scheduled_date",
                "title",
                "repeat_mode",
                "repeat_weekdays",
                "repeat_until",
                "category",
                "course",
                "notes",
            ]
        )

    def clean(self):
        cleaned_data = super().clean()
        if cleaned_data.get("repeat_mode") != self.REPEAT_WEEKLY:
            return cleaned_data

        weekdays = cleaned_data.get("repeat_weekdays") or []
        repeat_until = cleaned_data.get("repeat_until")
        scheduled_date = cleaned_data.get("scheduled_date")

        if not weekdays:
            self.add_error("repeat_weekdays", "請至少選擇一個重複星期。")
        if not repeat_until:
            self.add_error("repeat_until", "請選擇重複結束日期。")
        elif scheduled_date and repeat_until < scheduled_date:
            self.add_error("repeat_until", "重複結束日期不得早於安排日期。")
        elif scheduled_date and weekdays:
            recurrence_dates = self.get_recurrence_dates(cleaned_data)
            if not recurrence_dates:
                self.add_error(
                    "repeat_until",
                    "選擇的星期不在重複日期範圍內，請調整設定。",
                )
            elif len(recurrence_dates) > self.MAX_REPEAT_OCCURRENCES:
                self.add_error(
                    "repeat_until",
                    "重複事項超過 366 筆，請縮短日期範圍。",
                )
        return cleaned_data

    def get_recurrence_dates(self, cleaned_data=None):
        cleaned_data = cleaned_data or self.cleaned_data
        if cleaned_data.get("repeat_mode") != self.REPEAT_WEEKLY:
            return []

        scheduled_date = cleaned_data.get("scheduled_date")
        repeat_until = cleaned_data.get("repeat_until")
        weekdays = {int(day) for day in cleaned_data.get("repeat_weekdays") or []}
        if not scheduled_date or not repeat_until or repeat_until < scheduled_date:
            return []

        occurrences = []
        current_date = scheduled_date
        while current_date <= repeat_until:
            if current_date.weekday() in weekdays:
                occurrences.append(current_date)
            current_date += timedelta(days=1)
        return occurrences

    class Meta:
        model = StudyTask
        fields = ["scheduled_date", "title", "category", "course", "notes"]
        labels = {
            "scheduled_date": "安排日期",
            "title": "事項",
            "category": "分類",
            "course": "關聯課程（選填）",
            "notes": "備註",
        }
        widgets = {
            "scheduled_date": forms.DateInput(
                attrs={"type": "date"},
                format="%Y-%m-%d",
            ),
            "title": forms.TextInput(attrs={"maxlength": 120}),
            "notes": forms.Textarea(attrs={"rows": 4}),
        }


class StudyTimerStartForm(forms.Form):
    course = forms.ModelChoiceField(label="課程", queryset=Course.objects.none())
    mode = forms.ChoiceField(
        label="計時模式",
        choices=ActiveStudyTimer.Mode.choices,
        initial=ActiveStudyTimer.Mode.COUNT_UP,
    )
    focus_minutes = forms.IntegerField(label="讀書分鐘", min_value=1, required=False)
    break_minutes = forms.IntegerField(label="休息分鐘", min_value=1, required=False)

    def __init__(self, *args, owner, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["course"].queryset = Course.objects.filter(owner=owner)

    def clean(self):
        cleaned_data = super().clean()
        if cleaned_data.get("mode") == ActiveStudyTimer.Mode.POMODORO:
            if not cleaned_data.get("focus_minutes"):
                self.add_error("focus_minutes", "番茄鐘需要填寫正整數的讀書分鐘。")
            if not cleaned_data.get("break_minutes"):
                self.add_error("break_minutes", "番茄鐘需要填寫正整數的休息分鐘。")
        return cleaned_data


class QuestionForm(forms.ModelForm):
    images = MultipleImageField(
        required=False,
        label="題目圖片",
        help_text="可上傳 JPG、PNG 或 WEBP；每張最多 5MB，最多 5 張。",
        widget=MultipleImageInput(
            attrs={
                "accept": ".jpg,.jpeg,.png,.webp,image/jpeg,image/png,image/webp",
            }
        ),
    )

    def __init__(self, *args, existing_image_count=0, **kwargs):
        super().__init__(*args, **kwargs)
        self.existing_image_count = existing_image_count

    def clean_images(self):
        images = self.cleaned_data.get("images", [])
        if self.existing_image_count + len(images) > MAX_QUESTION_IMAGES:
            raise forms.ValidationError("每題最多可保留 5 張圖片。")

        validated_images = []
        for image in images:
            if image.size > MAX_QUESTION_IMAGE_SIZE:
                raise forms.ValidationError("每張圖片不可超過 5MB。")

            try:
                decoded_image = Image.open(image)
                image_format = decoded_image.format
                decoded_image.verify()
            except (UnidentifiedImageError, OSError, ValueError):
                raise forms.ValidationError("請上傳可讀取的 JPG、PNG 或 WEBP 圖片。")
            finally:
                image.seek(0)

            if image_format not in ALLOWED_QUESTION_IMAGE_FORMATS:
                raise forms.ValidationError("圖片僅支援 JPG、PNG 或 WEBP 格式。")

            image.name = f"question{QUESTION_IMAGE_SUFFIXES[image_format]}"
            validated_images.append(image)

        return validated_images

    def clean(self):
        cleaned_data = super().clean()
        text_fields = ("title", "content", "error_reason")
        has_text = any((cleaned_data.get(field) or "").strip() for field in text_fields)
        if not has_text and not cleaned_data.get("images"):
            raise forms.ValidationError("請輸入題目文字或上傳至少一張圖片。")
        return cleaned_data

    class Meta:
        model = Question
        fields = ["title", "content", "error_reason", "tags"]

        widgets = {
            "title": forms.TextInput(
                attrs={"placeholder": "例如：絕對誤差損失與中位數"}
            ),
            "content": forms.Textarea(attrs={"rows": 5}),
            "error_reason": forms.Textarea(attrs={"rows": 4}),
            "tags": forms.CheckboxSelectMultiple(),
        }

        help_texts = {
            "tags": "選填，可以選擇多個標籤。",
        }


class AttemptForm(forms.ModelForm):
    is_correct = forms.TypedChoiceField(
        label="這次結果",
        choices=(("True", "答對"), ("False", "答錯")),
        coerce=lambda value: value == "True",
        widget=forms.RadioSelect,
    )

    class Meta:
        model = Attempt
        fields = ["is_correct", "confidence", "note"]
        labels = {
            "confidence": "熟悉程度（選填）",
            "note": "重做心得（選填）",
        }
        widgets = {
            "note": forms.Textarea(
                attrs={"rows": 4, "placeholder": "例如：還要複習哪個步驟？"}
            ),
        }


class CourseSettingForm(forms.ModelForm):
    target_accuracy = forms.IntegerField(
        label="目標正確率（%）",
        min_value=0,
        max_value=100,
        initial=80,
        help_text="請輸入 0～100。",
    )
    review_interval = forms.IntegerField(
        label="複習間隔（天）",
        min_value=1,
        max_value=32767,
        initial=3,
        help_text="例如填寫 3，代表預計每 3 天複習一次。",
    )

    class Meta:
        model = CourseSetting
        fields = ["target_accuracy", "review_interval"]
