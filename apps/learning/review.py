from datetime import timedelta

from django.db.models import Prefetch
from django.utils import timezone

from .models import Attempt, Question


CONFIDENCE_PRIORITY = {
    Attempt.Confidence.UNFAMILIAR: 0,
    Attempt.Confidence.ORDINARY: 1,
    Attempt.Confidence.FAMILIAR: 2,
    "": 3,
}


def get_due_review_questions(user, current_date=None):
    """Return the user's due questions in the next-review order."""
    current_date = current_date or timezone.localdate()
    questions = (
        Question.objects.filter(
            chapter__course__owner=user,
            chapter__course__learning_setting__isnull=False,
        )
        .select_related("chapter", "chapter__course", "chapter__course__learning_setting")
        .prefetch_related(
            Prefetch(
                "attempts",
                queryset=Attempt.objects.filter(user=user).order_by(
                    "-attempted_at", "-created_at"
                ),
                to_attr="review_attempts",
            )
        )
    )

    due_questions = []
    for question in questions:
        if not question.review_attempts:
            continue

        latest_attempt = question.review_attempts[0]
        due_date = timezone.localdate(latest_attempt.attempted_at) + timedelta(
            days=question.chapter.course.learning_setting.review_interval
        )
        if due_date <= current_date:
            due_questions.append((question, latest_attempt, due_date))

    due_questions.sort(
        key=lambda item: (
            0 if not item[1].is_correct else 1,
            CONFIDENCE_PRIORITY[item[1].confidence],
            item[2],
            item[1].attempted_at,
            item[1].created_at,
        )
    )
    return [question for question, _, _ in due_questions]
