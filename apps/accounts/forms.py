from django import forms
from django.contrib.auth import get_user_model
from PIL import Image, UnidentifiedImageError

from .models import UserProfile


MAX_AVATAR_SIZE = 10 * 1024 * 1024
ALLOWED_AVATAR_FORMATS = {"JPEG", "PNG", "WEBP"}
AVATAR_SUFFIXES = {"JPEG": ".jpg", "PNG": ".png", "WEBP": ".webp"}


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
    username = forms.CharField(max_length=150, label="帳號名稱")
    avatar = forms.FileField(
        required=False,
        label="個人頭像",
        widget=forms.FileInput(
            attrs={"accept": ".jpg,.jpeg,.png,.webp,image/jpeg,image/png,image/webp"}
        ),
    )
    remove_avatar = forms.BooleanField(
        required=False,
        label="移除目前照片",
    )

    class Meta:
        model = UserProfile
        fields = ("display_name", "bio", "avatar")
        labels = {
            "display_name": "顯示名稱",
            "bio": "自我介紹",
        }
        widgets = {
            "bio": forms.Textarea(attrs={"rows": 5, "maxlength": 200}),
        }

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.user = user or getattr(self.instance, "user", None)
        if user is not None:
            self.fields["username"].initial = user.get_username()

    def clean_username(self):
        username = self.cleaned_data["username"]
        User = get_user_model()
        username_field = User._meta.get_field("username")
        username = username_field.clean(username, self.user)
        if self.user is None:
            return username
        if User.objects.exclude(pk=self.user.pk).filter(username__iexact=username).exists():
            raise forms.ValidationError("這個帳號名稱已被使用，請換一個。")
        return username

    def clean_avatar(self):
        avatar = self.cleaned_data.get("avatar")
        if not avatar:
            return avatar
        if avatar.size > MAX_AVATAR_SIZE:
            raise forms.ValidationError("頭像照片不可超過 10MB。")

        try:
            image = Image.open(avatar)
            image.verify()
            image_format = image.format
        except (UnidentifiedImageError, OSError, ValueError):
            raise forms.ValidationError("請上傳可讀取的 JPG、PNG 或 WEBP 圖片。")
        finally:
            avatar.seek(0)

        if image_format not in ALLOWED_AVATAR_FORMATS:
            raise forms.ValidationError("頭像僅支援 JPG、PNG 或 WEBP 格式。")
        avatar.name = f"avatar{AVATAR_SUFFIXES[image_format]}"
        return avatar


class ThemePreferenceForm(forms.Form):
    theme = forms.ChoiceField(choices=UserProfile.Theme.choices, widget=forms.RadioSelect)


class LanguagePreferenceForm(forms.Form):
    language = forms.ChoiceField(
        choices=UserProfile.Language.choices,
        widget=forms.RadioSelect,
    )
