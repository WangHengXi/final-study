from django import forms

from .models import UserProfile


class ProfileSignupForm(forms.Form):
    display_name = forms.CharField(
        max_length=50,
        label="顯示名稱",
        help_text="這個名稱會顯示在 StudyTrack 中。",
    )

    def signup(self, request, user):
        UserProfile.objects.create(
            user=user,
            display_name=self.cleaned_data["display_name"],
        )


class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ("display_name", "bio")
        labels = {
            "display_name": "顯示名稱／暱稱",
            "bio": "自我介紹",
        }
        widgets = {
            "bio": forms.Textarea(attrs={"rows": 5, "maxlength": 200}),
        }


class ThemePreferenceForm(forms.Form):
    theme = forms.ChoiceField(choices=UserProfile.Theme.choices, widget=forms.RadioSelect)
