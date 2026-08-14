"""Aliments, repas et items de repas (macros)."""
from django.conf import settings
from django.db import models

from core.models import BaseModel


class Food(BaseModel):
    name = models.CharField(max_length=160, db_index=True)
    brand = models.CharField(max_length=120, blank=True)
    category = models.ForeignKey("exercises.Category", null=True, blank=True,
                                 on_delete=models.SET_NULL, related_name="foods")
    serving_size_g = models.FloatField(default=100)
    calories = models.FloatField()          # pour serving_size_g
    protein_g = models.FloatField(default=0)
    carbs_g = models.FloatField(default=0)
    fat_g = models.FloatField(default=0)
    is_verified = models.BooleanField(default=False)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True,
                                   on_delete=models.SET_NULL, related_name="created_foods")

    def __str__(self):
        return self.name


class Meal(BaseModel):
    MEAL_TYPES = [("breakfast", "Petit-déjeuner"), ("lunch", "Déjeuner"),
                  ("dinner", "Dîner"), ("snack", "Collation")]
    SOURCES = [("manual", "Manuel"), ("photo", "Analyse photo")]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="meals")
    date = models.DateField(db_index=True)
    meal_type = models.CharField(max_length=15, choices=MEAL_TYPES)
    source = models.CharField(max_length=10, choices=SOURCES, default="manual")
    total_calories = models.FloatField(default=0)   # dénormalisé (recalculé)
    total_protein_g = models.FloatField(default=0)
    total_carbs_g = models.FloatField(default=0)
    total_fat_g = models.FloatField(default=0)
    notes = models.CharField(max_length=255, blank=True)

    class Meta(BaseModel.Meta):
        indexes = [models.Index(fields=["user", "date"])]

    def recompute_totals(self):
        agg = self.items.aggregate(
            c=models.Sum("calories"), p=models.Sum("protein_g"),
            g=models.Sum("carbs_g"), f=models.Sum("fat_g"),
        )
        self.total_calories = agg["c"] or 0
        self.total_protein_g = agg["p"] or 0
        self.total_carbs_g = agg["g"] or 0
        self.total_fat_g = agg["f"] or 0
        self.save(update_fields=["total_calories", "total_protein_g",
                                 "total_carbs_g", "total_fat_g", "updated_at"])


class MealItem(BaseModel):
    """Snapshot des macros au moment de l'ajout (indépendant des maj de Food)."""
    meal = models.ForeignKey(Meal, on_delete=models.CASCADE, related_name="items")
    food = models.ForeignKey(Food, null=True, blank=True, on_delete=models.SET_NULL, related_name="meal_items")
    food_name = models.CharField(max_length=160)      # conservé même si food supprimé
    quantity_g = models.FloatField(default=100)
    calories = models.FloatField(default=0)
    protein_g = models.FloatField(default=0)
    carbs_g = models.FloatField(default=0)
    fat_g = models.FloatField(default=0)
