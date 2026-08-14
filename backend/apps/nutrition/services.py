"""Analyse d'une photo de repas via l'AIService (estimations)."""
from apps.ai.services.ai_service import AIService


class MealPhotoAnalysisService:
    @staticmethod
    def analyze(image_file):
        image_bytes = image_file.read()
        result = AIService().analyze_meal(image_bytes)
        return {"items": result.items, "note": result.note}
