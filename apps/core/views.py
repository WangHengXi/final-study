from django.shortcuts import redirect, render
from datetime import timedelta
from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpResponse, JsonResponse
from django.utils import timezone
from django.views import View

from apps.accounts.forms import ThemePreferenceForm, UserProfileForm
from apps.accounts.models import UserProfile
from apps.learning.models import StudyTask


def get_user_profile(user):
    profile, _ = UserProfile.objects.get_or_create(user=user)
    return profile

class GoHomeView(View):
    def get(self, request):
        return redirect("core:home")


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
            },
        )


class ProfileView(LoginRequiredMixin, View):
    def get(self, request):
        profile = get_user_profile(request.user)
        display_name = profile.display_name or request.user.get_username()
        return render(
            request,
            "core/profile.html",
            {
                "profile": profile,
                "resolved_display_name": display_name,
                "avatar_text": display_name[:1],
            },
        )


class ProfileEditView(LoginRequiredMixin, View):
    template_name = "core/profile_edit.html"

    def get(self, request):
        return render(
            request,
            self.template_name,
            {"form": UserProfileForm(instance=get_user_profile(request.user))},
        )

    def post(self, request):
        profile = get_user_profile(request.user)
        form = UserProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            return redirect("core:profile")
        return render(request, self.template_name, {"form": form})


class SettingsView(LoginRequiredMixin, View):
    template_name = "core/settings.html"

    def get(self, request):
        profile = get_user_profile(request.user)
        return render(
            request,
            self.template_name,
            {
                "form": ThemePreferenceForm(initial={"theme": profile.theme}),
                "theme_choices": UserProfile.Theme.choices,
            },
        )

    def post(self, request):
        profile = get_user_profile(request.user)
        form = ThemePreferenceForm(request.POST)
        if form.is_valid():
            profile.theme = form.cleaned_data["theme"]
            profile.save(update_fields=["theme"])
            return redirect("core:settings")
        return render(
            request,
            self.template_name,
            {"form": form, "theme_choices": UserProfile.Theme.choices},
        )

class GreetingView(View):
    def get(self, request):
        name = request.GET.get("name", "訪客")
        context = {"name": name}
        return render(request, "core/greeting.html", context)


