"""Programmes, séances, jonctions d'exercices, séances réalisées et performances."""
from django.conf import settings
from django.db import models

from core.models import BaseModel

LEVELS = [("beginner", "Débutant"), ("intermediate", "Intermédiaire"), ("advanced", "Avancé")]
GOAL_TYPES = [
    ("lose_weight", "Perdre du poids"), ("maintain_weight", "Maintenir le poids"),
    ("gain_weight", "Prendre du poids"), ("gain_muscle", "Prendre de la masse"),
    ("gain_strength", "Développer la force"), ("improve_endurance", "Améliorer l'endurance"),
    ("improve_fitness", "Améliorer la condition physique"),
]


class TrainingProgram(BaseModel):
    """Template admin (owner=null, public) OU programme personnalisé (owner=user)."""
    name = models.CharField(max_length=140)
    description = models.TextField(blank=True)
    goal_type = models.CharField(max_length=20, choices=GOAL_TYPES)
    level = models.CharField(max_length=15, choices=LEVELS, default="beginner")
    duration_weeks = models.PositiveIntegerField(default=4)
    sessions_per_week = models.PositiveIntegerField(default=3)
    is_published = models.BooleanField(default=False)
    is_public = models.BooleanField(default=False)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True,
                              on_delete=models.CASCADE, related_name="programs")
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True,
                                   on_delete=models.SET_NULL, related_name="authored_programs")

    class Meta(BaseModel.Meta):
        indexes = [models.Index(fields=["owner", "is_public"])]

    def __str__(self):
        return self.name


class Workout(BaseModel):
    """Une séance (modèle) rattachée éventuellement à un programme."""
    name = models.CharField(max_length=140)
    objective = models.CharField(max_length=200, blank=True)
    level = models.CharField(max_length=15, choices=LEVELS, default="beginner")
    estimated_duration_min = models.PositiveIntegerField(default=45)
    program = models.ForeignKey(TrainingProgram, null=True, blank=True,
                                on_delete=models.CASCADE, related_name="workouts")
    order_in_program = models.PositiveIntegerField(default=0)

    class Meta(BaseModel.Meta):
        ordering = ["order_in_program", "-created_at"]

    def __str__(self):
        return self.name


class WorkoutExercise(BaseModel):
    """Jonction ordonnée séance ↔ exercice (paramètres personnalisables)."""
    workout = models.ForeignKey(Workout, on_delete=models.CASCADE, related_name="items")
    exercise = models.ForeignKey("exercises.Exercise", on_delete=models.PROTECT, related_name="workout_items")
    order = models.PositiveIntegerField(default=0)
    sets = models.PositiveIntegerField(default=3)
    reps = models.PositiveIntegerField(default=12)
    rest_s = models.PositiveIntegerField(default=60)
    target_weight = models.FloatField(null=True, blank=True)
    notes = models.CharField(max_length=255, blank=True)

    class Meta(BaseModel.Meta):
        ordering = ["order"]


class WorkoutSession(BaseModel):
    """Séance réellement réalisée par l'utilisateur."""
    STATUS = [("planned", "Planifiée"), ("in_progress", "En cours"), ("completed", "Terminée")]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="sessions")
    workout = models.ForeignKey(Workout, null=True, blank=True, on_delete=models.SET_NULL, related_name="sessions")
    status = models.CharField(max_length=15, choices=STATUS, default="planned")
    started_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    total_duration_s = models.PositiveIntegerField(default=0)
    estimated_calories = models.PositiveIntegerField(default=0)
    estimated_volume = models.FloatField(default=0)
    notes = models.TextField(blank=True)

    class Meta(BaseModel.Meta):
        indexes = [models.Index(fields=["user", "started_at"])]


class WorkoutPerformance(BaseModel):
    """Performance par série (historique fin pour les courbes de force)."""
    session = models.ForeignKey(WorkoutSession, on_delete=models.CASCADE, related_name="performances")
    workout_exercise = models.ForeignKey(WorkoutExercise, null=True, blank=True,
                                          on_delete=models.SET_NULL, related_name="performances")
    set_number = models.PositiveIntegerField(default=1)
    reps_done = models.PositiveIntegerField(default=0)
    weight_used = models.FloatField(default=0)
    rest_taken_s = models.PositiveIntegerField(default=0)
    is_completed = models.BooleanField(default=True)
