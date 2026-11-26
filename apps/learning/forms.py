from datetime import timedelta

from django import forms

from .models import Course, CourseSetting, Question, StudyTask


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


class QuestionForm(forms.ModelForm):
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
