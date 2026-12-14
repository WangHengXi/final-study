from django.core.files.storage import storages


def question_image_storage():
    """Resolve the dedicated storage lazily after Django settings load."""
    return storages["question_images"]
