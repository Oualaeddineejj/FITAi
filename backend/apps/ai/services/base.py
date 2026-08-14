"""Interface abstraite d'un fournisseur IA. Permet de changer de provider
sans toucher au reste du code (dependency inversion)."""
from abc import ABC, abstractmethod
from dataclasses import dataclass, field


@dataclass
class ChatMessage:
    role: str        # "system" | "user" | "assistant"
    content: str


@dataclass
class MealAnalysisResult:
    items: list = field(default_factory=list)  # [{name, quantity_g, calories, protein_g, carbs_g, fat_g}]
    note: str = "Résultats estimés. Vérifiez et corrigez avant d'enregistrer."


class AIProvider(ABC):
    """Contrat commun à tous les fournisseurs IA."""

    @abstractmethod
    def chat(self, messages: list[ChatMessage]) -> str:
        ...

    @abstractmethod
    def analyze_meal_image(self, image_bytes: bytes) -> MealAnalysisResult:
        ...
