import logging

from django.db import transaction
from django.db.models.signals import post_delete, post_save, pre_delete
from django.dispatch import receiver

from .course_list_cache import invalidate_course_list
from .models import Attempt, Chapter, Course, CourseSetting, Question, QuestionImage


logger = logging.getLogger(__name__)


@receiver(post_delete, sender=QuestionImage)
def delete_question_image_file(sender, instance, **kwargs):
    image_name = instance.image.name
    if not image_name:
        return

    storage = instance.image.storage

    def delete_file():
        try:
            storage.delete(image_name)
        except Exception:
            logger.exception("Could not delete private question image %s", image_name)

    transaction.on_commit(delete_file)


def _course_owner_id(instance):
    if isinstance(instance, Course):
        return instance.owner_id
    if isinstance(instance, Chapter):
        return instance.course.owner_id
    if isinstance(instance, Question):
        return instance.chapter.course.owner_id
    if isinstance(instance, CourseSetting):
        return instance.course.owner_id
    if isinstance(instance, Attempt):
        return instance.question.chapter.course.owner_id
    return None


@receiver(pre_delete, sender=Course)
@receiver(pre_delete, sender=Chapter)
@receiver(pre_delete, sender=Question)
@receiver(pre_delete, sender=CourseSetting)
@receiver(pre_delete, sender=Attempt)
def remember_course_owner_before_deletion(sender, instance, **kwargs):
    instance._course_list_owner_id = _course_owner_id(instance)


@receiver(post_save, sender=Course)
@receiver(post_save, sender=Chapter)
@receiver(post_save, sender=Question)
@receiver(post_save, sender=CourseSetting)
@receiver(post_save, sender=Attempt)
@receiver(post_delete, sender=Course)
@receiver(post_delete, sender=Chapter)
@receiver(post_delete, sender=Question)
@receiver(post_delete, sender=CourseSetting)
@receiver(post_delete, sender=Attempt)
def invalidate_course_list_for_related_change(sender, instance, **kwargs):
    owner_id = getattr(instance, "_course_list_owner_id", None)
    if owner_id is None:
        owner_id = _course_owner_id(instance)
    if owner_id is not None:
        invalidate_course_list(owner_id)
