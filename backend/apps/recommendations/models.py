"""Recommandations personnalisées générées à partir des données utilisateur."""
from django.conf import settings
from django.db import models

from core.models import BaseModel


class Recommendation(BaseModel):
    TYPES = [
        ("workout", "Séance recommandée"), ("alt_exercise", "Exercice alternatif"),
        ("reminder", "Rappel d'entraînement"), ("progression", "Suggestion de progression"),
        ("nutrition", "Recommandation nutritionnelle"), ("weekly_goal", "Objectif hebdomadaire"),
    ]
    STATUS = [("new", "Nouvelle"), ("seen", "Vue"), ("applied", "Appliquée"), ("dismissed", "Rejetée")]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="recommendations")
    type = models.CharField(max_length=20, choices=TYPES)
    title = models.CharField(max_length=160)
    body = models.TextField(blank=True)
    payload = models.JSONField(default=dict, blank=True)
    status = models.CharField(max_length=12, choices=STATUS, default="new")
    generated_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField(null=True, blank=True)

    class Meta(BaseModel.Meta):
        indexes = [models.Index(fields=["user", "status"])]
