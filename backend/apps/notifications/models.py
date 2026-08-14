"""Notifications in-app / email."""
from django.conf import settings
from django.db import models

from core.models import BaseModel


class Notification(BaseModel):
    TYPES = [
        ("workout_planned", "Séance prévue"), ("reminder", "Rappel"),
        ("goal_reached", "Objectif atteint"), ("new_record", "Nouveau record"),
        ("weight_tracking", "Rappel suivi du poids"), ("progression", "Progression"),
        ("system", "Message système"),
    ]
    CHANNELS = [("in_app", "In-app"), ("email", "Email")]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="notifications")
    type = models.CharField(max_length=20, choices=TYPES, default="system")
    title = models.CharField(max_length=160)
    message = models.TextField(blank=True)
    channel = models.CharField(max_length=10, choices=CHANNELS, default="in_app")
    is_read = models.BooleanField(default=False)
    read_at = models.DateTimeField(null=True, blank=True)

    class Meta(BaseModel.Meta):
        indexes = [models.Index(fields=["user", "is_read"])]
