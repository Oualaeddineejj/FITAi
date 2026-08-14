"""Façade unique utilisée par les vues. Sélectionne le fournisseur via les réglages."""
from django.conf import settings

from .base import ChatMessage, MealAnalysisResult
from .mock_provider import MockAIProvider


def get_provider():
    if settings.AI_PROVIDER == "openai" and settings.OPENAI_API_KEY:
        from .openai_provider import OpenAIProvider
        return OpenAIProvider()
    return MockAIProvider()


class AIService:
    """Point d'entrée métier pour l'IA (chat + analyse d'images)."""

    def __init__(self, provider=None):
        self.provider = provider or get_provider()

    SYSTEM_PROMPT = (
        "Tu es FITAI, un coach sportif et nutritionnel bienveillant. "
        "Tu donnes des estimations et des conseils généraux, jamais des avis médicaux. "
        "Tu utilises les données de profil fournies pour personnaliser tes réponses."
    )

    def chat(self, user_message: str, history=None, context: dict | None = None) -> str:
        messages = [ChatMessage("system", self.SYSTEM_PROMPT)]
        if context:
            messages.append(ChatMessage("system", f"Profil utilisateur (autorisé): {context}"))
        for m in history or []:
            messages.append(ChatMessage(m["role"], m["content"]))
        messages.append(ChatMessage("user", user_message))
        return self.provider.chat(messages)

    def analyze_meal(self, image_bytes: bytes) -> MealAnalysisResult:
        return self.provider.analyze_meal_image(image_bytes)
