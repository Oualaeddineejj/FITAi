"""Validateurs partagés (uploads d'images notamment)."""
from django.conf import settings
from django.core.exceptions import ValidationError


def validate_image_size(image):
    limit_mb = getattr(settings, "MAX_UPLOAD_IMAGE_MB", 5)
    if image.size > limit_mb * 1024 * 1024:
        raise ValidationError(f"L'image ne doit pas dépasser {limit_mb} Mo.")
