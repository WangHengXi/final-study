import logging

from django.conf import settings
from django.shortcuts import redirect, render
from datetime import timedelta
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db import transaction
from django.http import HttpResponse, HttpResponseRedirect, JsonResponse
from django.urls import reverse
from django.utils import timezone, translation
from django.utils.http import url_has_allowed_host_and_scheme
from django.utils.translation import check_for_language
from django.views import View

from apps.accounts.forms import LanguagePreferenceForm, ThemePreferenceForm, UserProfileForm
from apps.accounts.models import UserProfile
from apps.core.context_processors import get_profile_avatar_url
from apps.learning.models import StudyTask
from apps.learning.review import get_due_review_questions


logger = logging.getLogger(__name__)


def get_user_profile(user):
    profile, _ = UserProfile.objects.get_or_create(user=user)
    return profile


def profile_template_context(user, profile):
    display_name = profile.display_name or user.get_username()
    avatar_url = get_profile_avatar_url(profile)
    return {
        "profile": profile,
        "resolved_display_name": display_name,
        "avatar_text": display_name[:1],
        "avatar_url": avatar_url,
        "avatar_error": (
            "目前無法載入頭像，請稍後再試。"
            if profile.avatar and not avatar_url
            else ""
        ),
    }


def delete_stored_avatar(storage, name):
    try:
        storage.delete(name)
    except Exception:
        logger.exception("Could not delete obsolete profile avatar %s", name)

class GoHomeView(View):
    def get(self, request):
        return redirect("core:home")


class LanguageSelectionView(View):
    session_key = "interface_language"

    def post(self, request):
        next_url = request.POST.get("next", "")
        if not url_has_allowed_host_and_scheme(
            next_url,
            allowed_hosts={request.get_host()},
            require_https=request.is_secure(),
        ):
            next_url = reverse("core:home")

        language = request.POST.get("language")
        if language in dict(settings.LANGUAGES) and check_for_language(language):
            request.session[self.session_key] = language
            translation.activate(language)

        return HttpResponseRedirect(next_url)


class TextResponseView(View):
    def get(self, request):
        return HttpResponse(
            "這是一份由 HttpResponse 回傳的純文字。",
            content_type="text/plain; charset=utf-8",
        )


class JsonResponseView(View):
    def get(self, request):
        return JsonResponse(
            {
                "message": "這是一份由 JsonResponse 回傳的資料。",
                "course": "Python 全端開發",
            },
            status=200,
        )

class HomeView(View):
    def get(self, request):
        return render(request, "core/home.html")


class OverviewView(LoginRequiredMixin, View):
    def get(self, request):
        today = timezone.localdate()
        today_tasks = StudyTask.objects.filter(
            owner=request.user,
            scheduled_date=today,
        ).select_related("course")
        week_start = today - timedelta(days=today.weekday())
        week_end = week_start + timedelta(days=7)
        tasks_by_date = {}
        for task in StudyTask.objects.filter(
            owner=request.user,
            scheduled_date__gte=week_start,
            scheduled_date__lt=week_end,
        ).select_related("course"):
            tasks_by_date.setdefault(task.scheduled_date, []).append(task)
        weekday_labels = ("週一", "週二", "週三", "週四", "週五", "週六", "週日")
        week_plan = [
            {
                "date": week_start + timedelta(days=offset),
                "weekday_label": weekday_labels[offset],
                "tasks": tasks_by_date.get(week_start + timedelta(days=offset), []),
            }
            for offset in range(7)
        ]
        return render(
            request,
            "core/dashboard.html",
            {
                "today": today,
                "today_tasks": today_tasks,
                "week_plan": week_plan,
                "due_review_count": len(get_due_review_questions(request.user, today)),
            },
        )


class ProfileView(LoginRequiredMixin, View):
    def get(self, request):
        profile = get_user_profile(request.user)
        return render(
            request,
            "core/profile.html",
            profile_template_context(request.user, profile),
        )


class ProfileEditView(LoginRequiredMixin, View):
    template_name = "core/profile_edit.html"

    def get(self, request):
        profile = get_user_profile(request.user)
        return render(
            request,
            self.template_name,
            {
                **profile_template_context(request.user, profile),
                "form": UserProfileForm(instance=profile, user=request.user),
            },
        )

    def post(self, request):
        profile = get_user_profile(request.user)
        old_avatar_name = profile.avatar.name if profile.avatar else ""
        old_avatar_storage = profile.avatar.storage if old_avatar_name else None
        form = UserProfileForm(
            request.POST,
            request.FILES,
            instance=profile,
            user=request.user,
        )
        if form.is_valid():
            uploaded_avatar = request.FILES.get("avatar")
            should_remove_avatar = (
                form.cleaned_data.get("remove_avatar") and not uploaded_avatar
            )
            if should_remove_avatar:
                form.instance.avatar = None
            elif not uploaded_avatar:
                form.instance.avatar = old_avatar_name

            try:
                with transaction.atomic():
                    request.user.username = form.cleaned_data["username"]
                    request.user.save(update_fields=["username"])
                    saved_profile = form.save()
            except Exception:
                logger.exception("Could not save profile avatar for user %s", request.user.pk)
                form.instance.avatar = old_avatar_name
                form.add_error("avatar", "目前無法儲存頭像，請稍後再試。")
                return render(
                    request,
                    self.template_name,
                    {**profile_template_context(request.user, profile), "form": form},
                )
            if (
                old_avatar_name
                and old_avatar_storage
                and old_avatar_name != saved_profile.avatar.name
            ):
                transaction.on_commit(
                    lambda: delete_stored_avatar(old_avatar_storage, old_avatar_name)
                )
            return redirect("core:profile")
        return render(
            request,
            self.template_name,
            {**profile_template_context(request.user, profile), "form": form},
        )


class SettingsView(LoginRequiredMixin, View):
    template_name = "core/settings.html"

    def context(self, profile, *, theme_form=None, language_form=None):
        return {
            "form": theme_form or ThemePreferenceForm(initial={"theme": profile.theme}),
            "language_form": language_form
            or LanguagePreferenceForm(initial={"language": profile.language}),
            "theme_choices": UserProfile.Theme.choices,
        }

    def get(self, request):
        profile = get_user_profile(request.user)
        return render(
            request,
            self.template_name,
            self.context(profile),
        )

    def post(self, request):
        profile = get_user_profile(request.user)
        if "language" in request.POST:
            language_form = LanguagePreferenceForm(request.POST)
            if language_form.is_valid():
                profile.language = language_form.cleaned_data["language"]
                profile.save(update_fields=["language"])
                request.session[LanguageSelectionView.session_key] = profile.language
                return redirect("core:settings")
            return render(request, self.template_name, self.context(profile, language_form=language_form))

        form = ThemePreferenceForm(request.POST)
        if form.is_valid():
            profile.theme = form.cleaned_data["theme"]
            profile.save(update_fields=["theme"])
            return redirect("core:settings")
        return render(request, self.template_name, self.context(profile, theme_form=form))

class GreetingView(View):
    def get(self, request):
        name = request.GET.get("name", "訪客")
        context = {"name": name}
        return render(request, "core/greeting.html", context)


