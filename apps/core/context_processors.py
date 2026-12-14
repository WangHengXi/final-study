import logging
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

from apps.accounts.models import UserProfile
from apps.social.services import has_study_buddy_attention


logger = logging.getLogger(__name__)


def get_profile_avatar_url(profile):
    if not profile or not profile.avatar:
        return ""
    try:
        url = profile.avatar.url
        parts = urlsplit(url)
        versioned_query = urlencode(
            [*parse_qsl(parts.query, keep_blank_values=True), ("v", profile.avatar.name)]
        )
        return urlunsplit(parts._replace(query=versioned_query))
    except Exception:
        logger.exception("Could not resolve profile avatar URL for profile %s", profile.pk)
        return ""


def active_user_theme(request):
    theme = UserProfile.Theme.LAVENDER
    profile = None
    display_name = ""
    avatar_text = ""
    avatar_url = ""
    avatar_error = ""
    study_buddy_attention = False
    if request.user.is_authenticated:
        profile, _ = UserProfile.objects.get_or_create(user=request.user)
        if profile.theme in UserProfile.Theme.values:
            theme = profile.theme
        display_name = profile.display_name or request.user.get_username()
        avatar_text = display_name[:1]
        avatar_url = get_profile_avatar_url(profile)
        if profile.avatar and not avatar_url:
            avatar_error = "目前無法載入頭像，請稍後再試。"
        study_buddy_attention = has_study_buddy_attention(request.user)
    return {
        "active_theme": theme,
        "active_user_profile": profile,
        "active_user_display_name": display_name,
        "active_user_avatar_text": avatar_text,
        "active_user_avatar_url": avatar_url,
        "active_user_avatar_error": avatar_error,
        "study_buddy_attention": study_buddy_attention,
    }
