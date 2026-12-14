from django.conf import settings
from django.utils import translation

from apps.accounts.models import UserProfile


class SavedLocaleMiddleware:
    """Prefer an account setting or anonymous session over browser defaults."""

    session_key = "interface_language"

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        language = request.session.get(self.session_key)
        if request.user.is_authenticated:
            try:
                profile = request.user.profile
            except UserProfile.DoesNotExist:
                profile = None
            language = getattr(profile, "language", None) or language

        if language in dict(settings.LANGUAGES):
            translation.activate(language)
            request.LANGUAGE_CODE = translation.get_language()

        return self.get_response(request)
