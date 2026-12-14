from django.urls import path

from .views import (
    AttemptCreateView,
    AttemptDeleteView,
    AttemptUpdateView,
    ChapterCreateView,
    CourseCreateView,
    CourseDeleteConfirmView,
    CourseDeleteView,
    CourseDataView,
    CourseDetailView,
    CourseListView,
    QuestionCreateView,
    QuestionDeleteView,
    QuestionDetailView,
    QuestionImageView,
    QuestionImageDeleteView,
    QuestionUpdateView,
    ReviewAnalyticsView,
    ReviewView,
    CourseSettingUpdateView,
    StudyCalendarView,
    StudyTaskCreateView,
    StudyTaskDeleteView,
    StudyTaskEditView,
    StudyTaskToggleView,
    StudyTimerStartView,
    StudyTimerContinueView,
    StudyTimerStopView,
    StudyTimeReviewView,
    StudyTimerView,
    StudyTimerDiscardView,
)

app_name = "learning"

urlpatterns = [
    path("timer/", StudyTimerView.as_view(), name="study-timer"),
    path("timer/start/", StudyTimerStartView.as_view(), name="study-timer-start"),
    path("timer/stop/", StudyTimerStopView.as_view(), name="study-timer-stop"),
    path("timer/continue/", StudyTimerContinueView.as_view(), name="study-timer-continue"),
    path("timer/discard/", StudyTimerDiscardView.as_view(), name="study-timer-discard"),
    path("study-time/", StudyTimeReviewView.as_view(), name="study-time-review"),
    path("review/analytics/", ReviewAnalyticsView.as_view(), name="review-analytics"),
    path("review/", ReviewView.as_view(), name="review"),
    path(
        "calendar/",
        StudyCalendarView.as_view(),
        name="study-calendar",
    ),
    path(
        "calendar/tasks/create/",
        StudyTaskCreateView.as_view(),
        name="study-task-create",
    ),
    path(
        "calendar/tasks/<int:task_id>/edit/",
        StudyTaskEditView.as_view(),
        name="study-task-edit",
    ),
    path(
        "calendar/tasks/<int:task_id>/toggle/",
        StudyTaskToggleView.as_view(),
        name="study-task-toggle",
    ),
    path(
        "calendar/tasks/<int:task_id>/delete/",
        StudyTaskDeleteView.as_view(),
        name="study-task-delete",
    ),
    path(
        "courses/",
        CourseListView.as_view(),
        name="course-list",
    ),
    path(
        "courses/create/",
        CourseCreateView.as_view(),
        name="course-create",
    ),
    path(
        "courses/data/",
        CourseDataView.as_view(),
        name="course-data",
    ),
    path(
        "courses/<int:course_id>/",
        CourseDetailView.as_view(),
        name="course-detail",
    ),
    path("courses/<int:course_id>/delete/confirm/", CourseDeleteConfirmView.as_view(), name="course-delete-confirm"),
    path("courses/<int:course_id>/delete/", CourseDeleteView.as_view(), name="course-delete"),
    path(
        "courses/<int:course_id>/chapters/create/",
        ChapterCreateView.as_view(),
        name="chapter-create",
    ),
    path(
        "chapters/<int:chapter_id>/questions/create/",
        QuestionCreateView.as_view(),
        name="question-create",
    ),
    path(
        "questions/<int:question_id>/",
        QuestionDetailView.as_view(),
        name="question-detail",
    ),
    path(
        "questions/<int:question_id>/edit/",
        QuestionUpdateView.as_view(),
        name="question-edit",
    ),
    path(
        "questions/<int:question_id>/delete/",
        QuestionDeleteView.as_view(),
        name="question-delete",
    ),
    path(
        "question-images/<int:image_id>/",
        QuestionImageView.as_view(),
        name="question-image",
    ),
    path(
        "questions/<int:question_id>/images/<int:image_id>/delete/",
        QuestionImageDeleteView.as_view(),
        name="question-image-delete",
    ),
    path(
        "questions/<int:question_id>/attempts/create/",
        AttemptCreateView.as_view(),
        name="attempt-create",
    ),
    path(
        "questions/<int:question_id>/attempts/<int:attempt_id>/edit/",
        AttemptUpdateView.as_view(),
        name="attempt-edit",
    ),
    path(
        "questions/<int:question_id>/attempts/<int:attempt_id>/delete/",
        AttemptDeleteView.as_view(),
        name="attempt-delete",
    ),
    path(
        "courses/<int:course_id>/settings/",
        CourseSettingUpdateView.as_view(),
        name="course-setting",
    ),
]
