from django import forms
from django.db import transaction

from allauth.socialaccount.forms import SignupForm as SocialSignupForm

from .models import UserProfile


class SocialProfileSignupForm(SocialSignupForm):
    """Collect the names StudyTrack needs before a social account is created."""

    display_name = forms.CharField(max_length=50, label="顯示名稱")
    field_order = ("username", "display_name")

    def __init__(self, *args, **kwargs):
        sociallogin = kwargs.get("sociallogin")
        super().__init__(*args, **kwargs)
        self.fields["username"].label = "帳號名稱"
        self.fields["username"].help_text = "用於讀書夥伴搜尋，例如 @studytrack。"
        self.fields["username"].widget.attrs["autocomplete"] = "username"

        # The verified identity comes from the OAuth provider. Keeping this
        # disabled field lets django-allauth save that address without showing
        # an editable email field in the two-name onboarding screen.
        self.fields["email"].disabled = True
        self.fields["email"].widget = forms.HiddenInput()
        for name in ("password1", "password2"):
            self.fields.pop(name, None)
        if sociallogin and sociallogin.account.extra_data.get("name"):
            self.fields["display_name"].initial = sociallogin.account.extra_data["name"]

    @transaction.atomic
    def save(self, request):
        user = super().save(request)
        profile, _ = UserProfile.objects.get_or_create(user=user)
        profile.display_name = self.cleaned_data["display_name"]
        profile.save(update_fields=["display_name"])
        return user
