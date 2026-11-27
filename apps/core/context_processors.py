from apps.accounts.models import UserProfile


def active_user_theme(request):
    theme = UserProfile.Theme.LAVENDER
    profile = None
    display_name = ""
    avatar_text = ""
    if request.user.is_authenticated:
        profile, _ = UserProfile.objects.get_or_create(user=request.user)
        if profile.theme in UserProfile.Theme.values:
            theme = profile.theme
        display_name = profile.display_name or request.user.get_username()
        avatar_text = display_name[:1]
    return {
        "active_theme": theme,
        "active_user_profile": profile,
        "active_user_display_name": display_name,
        "active_user_avatar_text": avatar_text,
    }
