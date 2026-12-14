from django.urls import path

from .views import BuddyActivityView, StudyBuddyView


app_name = "social"
urlpatterns = [
    path("", StudyBuddyView.as_view(), name="study-buddies"),
    path("<int:friendship_id>/", BuddyActivityView.as_view(), name="buddy-activity"),
]
