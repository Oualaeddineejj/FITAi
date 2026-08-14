"""Fournisseur factice — permet de démontrer/tester sans clé API ni réseau."""
from .base import AIProvider, ChatMessage, MealAnalysisResult


class MockAIProvider(AIProvider):
    def chat(self, messages: list[ChatMessage]) -> str:
        last = next((m.content for m in reversed(messages) if m.role == "user"), "")
        return (
            "【Démo IA】 Voici une réponse simulée à : "
            f"\"{last[:120]}\". Configure AI_PROVIDER=openai et OPENAI_API_KEY "
            "pour activer le vrai assistant. (Ceci est une estimation, pas un avis médical.)"
        )

    def analyze_meal_image(self, image_bytes: bytes) -> MealAnalysisResult:
        return MealAnalysisResult(items=[
            {"name": "Poulet grillé", "quantity_g": 150, "calories": 248,
             "protein_g": 46.5, "carbs_g": 0, "fat_g": 5.4},
            {"name": "Riz blanc cuit", "quantity_g": 180, "calories": 234,
             "protein_g": 4.9, "carbs_g": 51, "fat_g": 0.5},
        ])
