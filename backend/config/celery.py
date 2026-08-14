"""Configuration Celery pour les tâches asynchrones (emails, IA, notifications)."""
import os
from celery import Celery

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.development")
app = Celery("fitai")
app.config_from_object("django.conf:settings", namespace="CELERY")
app.autodiscover_tasks()
