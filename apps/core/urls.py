from django.urls import path

from .views import (
    GoHomeView,
    GreetingView,
    HomeView,
    JsonResponseView,
    OverviewView,
    ProfileEditView,
    ProfileView,
    SettingsView,
    TextResponseView,
)

app_name = "core"

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("overview/", OverviewView.as_view(), name="overview"),
    path("profile/", ProfileView.as_view(), name="profile"),
    path("profile/edit/", ProfileEditView.as_view(), name="profile-edit"),
    path("settings/", SettingsView.as_view(), name="settings"),
    path("text/", TextResponseView.as_view(), name="text"),
    path("json/", JsonResponseView.as_view(), name="json"),
    path("go-home/", GoHomeView.as_view(), name="go-home"),
    path("greeting/", GreetingView.as_view(), name="greeting"),
]

