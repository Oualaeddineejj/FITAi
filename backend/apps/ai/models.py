"""Conversations et messages de l'assistant IA."""
from django.conf import settings
from django.db import models

from core.models import BaseModel


class AIConversation(BaseModel):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="ai_conversations")
    title = models.CharField(max_length=160, default="Nouvelle conversation")
    context_snapshot = models.JSONField(default=dict, blank=True)  # données profil autorisées

    def __str__(self):
        return f"{self.title} — {self.user.email}"


class AIMessage(BaseModel):
    ROLES = [("system", "Système"), ("user", "Utilisateur"), ("assistant", "Assistant")]
    conversation = models.ForeignKey(AIConversation, on_delete=models.CASCADE, related_name="messages")
    role = models.CharField(max_length=12, choices=ROLES)
    content = models.TextField()
    tokens = models.PositiveIntegerField(null=True, blank=True)
    provider = models.CharField(max_length=40, default="openai")

    class Meta(BaseModel.Meta):
        ordering = ["created_at"]
