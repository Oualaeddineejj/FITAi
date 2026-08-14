"""Fournisseur OpenAI (GPT + Vision). La clé API reste côté serveur."""
import base64
import json

from django.conf import settings

from .base import AIProvider, ChatMessage, MealAnalysisResult


class OpenAIProvider(AIProvider):
    def __init__(self):
        from openai import OpenAI  # import différé
        self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
        self.chat_model = settings.OPENAI_CHAT_MODEL
        self.vision_model = settings.OPENAI_VISION_MODEL

    def chat(self, messages: list[ChatMessage]) -> str:
        resp = self.client.chat.completions.create(
            model=self.chat_model,
            messages=[{"role": m.role, "content": m.content} for m in messages],
            temperature=0.6,
        )
        return resp.choices[0].message.content

    def analyze_meal_image(self, image_bytes: bytes) -> MealAnalysisResult:
        b64 = base64.b64encode(image_bytes).decode()
        prompt = (
            "Identifie les aliments de cette photo de repas. Réponds STRICTEMENT "
            "en JSON: {\"items\":[{\"name\":\"\",\"quantity_g\":0,\"calories\":0,"
            "\"protein_g\":0,\"carbs_g\":0,\"fat_g\":0}]}. Estimations uniquement."
        )
        resp = self.client.chat.completions.create(
            model=self.vision_model,
            messages=[{"role": "user", "content": [
                {"type": "text", "text": prompt},
                {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{b64}"}},
            ]}],
            temperature=0.2,
        )
        try:
            data = json.loads(resp.choices[0].message.content)
            return MealAnalysisResult(items=data.get("items", []))
        except (ValueError, KeyError):
            return MealAnalysisResult(items=[])
