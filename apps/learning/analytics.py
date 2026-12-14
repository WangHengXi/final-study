from datetime import timedelta

from django.utils import timezone

from .models import Attempt, CourseSetting
from .review import get_due_review_questions


def _percentage(correct_count, attempt_count):
    if not attempt_count:
        return None
    return round(correct_count * 100 / attempt_count)


def _empty_summary(name, **identifiers):
    return {
        **identifiers,
        "name": name,
        "attempt_count": 0,
        "correct_count": 0,
        "accuracy": None,
    }


def build_review_analytics(user, current_date=None):
    """Build private, presentation-ready review analytics for one user."""
    current_date = current_date or timezone.localdate()
    attempts = list(
        Attempt.objects.filter(
            user=user,
            question__chapter__course__owner=user,
        ).select_related("question__chapter__course__learning_setting")
    )
    courses = {}
    chapters = {}
    recent_start = current_date - timedelta(days=6)
    previous_end = current_date - timedelta(days=7)
    previous_start = current_date - timedelta(days=13)
    recent_attempts = []
    previous_attempts = []

    for attempt in attempts:
        question = attempt.question
        chapter = question.chapter
        course = chapter.course
        course_summary = courses.setdefault(
            course.id,
            _empty_summary(course.name, id=course.id, target_accuracy=None),
        )
        try:
            target_accuracy = course.learning_setting.target_accuracy
        except CourseSetting.DoesNotExist:
            target_accuracy = None
        course_summary["target_accuracy"] = target_accuracy
        course_summary["attempt_count"] += 1
        course_summary["correct_count"] += int(attempt.is_correct)

        chapter_summary = chapters.setdefault(
            chapter.id,
            _empty_summary(
                chapter.name,
                id=chapter.id,
                course_name=course.name,
                order=chapter.order,
            ),
        )
        chapter_summary["attempt_count"] += 1
        chapter_summary["correct_count"] += int(attempt.is_correct)

        attempt_date = timezone.localdate(attempt.attempted_at)
        if recent_start <= attempt_date <= current_date:
            recent_attempts.append(attempt)
        elif previous_start <= attempt_date <= previous_end:
            previous_attempts.append(attempt)

    for summary in courses.values():
        summary["accuracy"] = _percentage(
            summary["correct_count"], summary["attempt_count"]
        )
        summary["below_target"] = (
            summary["target_accuracy"] is not None
            and summary["accuracy"] < summary["target_accuracy"]
        )

    for summary in chapters.values():
        summary["accuracy"] = _percentage(
            summary["correct_count"], summary["attempt_count"]
        )

    recent_correct = sum(attempt.is_correct for attempt in recent_attempts)
    previous_correct = sum(attempt.is_correct for attempt in previous_attempts)
    recent_accuracy = _percentage(recent_correct, len(recent_attempts))
    previous_accuracy = _percentage(previous_correct, len(previous_attempts))
    if recent_accuracy is None or previous_accuracy is None:
        trend_status = "insufficient"
    elif recent_accuracy > previous_accuracy:
        trend_status = "improving"
    elif recent_accuracy < previous_accuracy:
        trend_status = "declining"
    else:
        trend_status = "stable"

    due_questions = get_due_review_questions(user, current_date)
    return {
        "courses": sorted(courses.values(), key=lambda item: (item["accuracy"], item["name"])),
        "chapters": sorted(
            chapters.values(),
            key=lambda item: (item["accuracy"], item["order"], item["course_name"], item["name"]),
        ),
        "trend": {
            "recent_start": recent_start,
            "recent_end": current_date,
            "recent_attempt_count": len(recent_attempts),
            "recent_accuracy": recent_accuracy,
            "previous_start": previous_start,
            "previous_end": previous_end,
            "previous_attempt_count": len(previous_attempts),
            "previous_accuracy": previous_accuracy,
            "status": trend_status,
        },
        "due_questions": due_questions[:5],
        "due_question_count": len(due_questions),
    }
