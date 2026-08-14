"""Réglages de développement : DEBUG, emails en console, CORS large."""
from .base import *  # noqa

DEBUG = True
ALLOWED_HOSTS = ["*"]

EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"
DEFAULT_FROM_EMAIL = "FITAI <no-reply@fitai.local>"

# En dev, exécuter les tâches Celery de façon synchrone si demandé.
CELERY_TASK_ALWAYS_EAGER = config("CELERY_TASK_ALWAYS_EAGER", default=False, cast=bool)

CORS_ALLOW_ALL_ORIGINS = True
