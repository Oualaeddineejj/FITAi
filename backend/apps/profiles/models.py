"""Profil sportif, objectifs fitness et nutritionnels."""
from django.conf import settings
from django.db import models

from core.models import BaseModel

GENDER_CHOICES = [("male", "Homme"), ("female", "Femme"), ("other", "Autre")]
FITNESS_LEVELS = [("beginner", "Débutant"), ("intermediate", "Intermédiaire"), ("advanced", "Avancé")]
ACTIVITY_LEVELS = [
    ("sedentary", "Sédentaire"), ("light", "Légèrement actif"),
    ("moderate", "Modérément actif"), ("active", "Actif"), ("very_active", "Très actif"),
]
GOAL_TYPES = [
    ("lose_weight", "Perdre du poids"), ("maintain_weight", "Maintenir le poids"),
    ("gain_weight", "Prendre du poids"), ("gain_muscle", "Prendre de la masse musculaire"),
    ("gain_strength", "Développer la force"), ("improve_endurance", "Améliorer l'endurance"),
    ("improve_fitness", "Améliorer la condition physique"),
]


class UserProfile(BaseModel):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile")
    first_name = models.CharField(max_length=80, blank=True)
    age = models.PositiveIntegerField(null=True, blank=True)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, blank=True)
    height_cm = models.FloatField(null=True, blank=True)
    weight_kg = models.FloatField(null=True, blank=True)
    fitness_level = models.CharField(max_length=15, choices=FITNESS_LEVELS, blank=True)
    activity_level = models.CharField(max_length=15, choices=ACTIVITY_LEVELS, default="light")
    sessions_per_week = models.PositiveIntegerField(default=3)
    session_duration_min = models.PositiveIntegerField(default=45)
    available_equipment = models.ManyToManyField("exercises.Equipment", blank=True, related_name="profiles")
    sport_preferences = models.JSONField(default=list, blank=True)
    constraints = models.JSONField(default=list, blank=True)   # exercices/mouvements à éviter
    notification_preferences = models.JSONField(default=dict, blank=True)
    dietary_preferences = models.JSONField(default=list, blank=True)
    onboarding_completed = models.BooleanField(default=False)

    def __str__(self):
        return f"Profil de {self.user.email}"


class FitnessGoal(BaseModel):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="goals")
    goal_type = models.CharField(max_length=20, choices=GOAL_TYPES)
    target_weight_kg = models.FloatField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    start_date = models.DateField(auto_now_add=True)

    class Meta(BaseModel.Meta):
        indexes = [models.Index(fields=["user", "is_active"])]


class NutritionGoal(BaseModel):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="nutrition_goals")
    daily_calories = models.PositiveIntegerField()      # estimation
    protein_g = models.PositiveIntegerField()
    carbs_g = models.PositiveIntegerField()
    fat_g = models.PositiveIntegerField()
    computed_from = models.CharField(max_length=60, default="mifflin_st_jeor")
    is_active = models.BooleanField(default=True)

    class Meta(BaseModel.Meta):
        indexes = [models.Index(fields=["user", "is_active"])]
