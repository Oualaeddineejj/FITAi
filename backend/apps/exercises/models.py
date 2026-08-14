"""Catalogue : groupes musculaires, équipements, catégories, exercices."""
from django.conf import settings
from django.db import models

from core.models import BaseModel

LEVELS = [("beginner", "Débutant"), ("intermediate", "Intermédiaire"), ("advanced", "Avancé")]


class MuscleGroup(BaseModel):
    name = models.CharField(max_length=80, unique=True)
    slug = models.SlugField(max_length=90, unique=True)
    body_region = models.CharField(max_length=40, blank=True)

    def __str__(self):
        return self.name


class Equipment(BaseModel):
    name = models.CharField(max_length=80, unique=True)
    slug = models.SlugField(max_length=90, unique=True)
    icon = models.CharField(max_length=60, blank=True)

    def __str__(self):
        return self.name


class Category(BaseModel):
    """Catégorie partagée (exercices et articles CMS)."""
    TYPES = [("exercise", "Exercice"), ("article", "Article")]
    name = models.CharField(max_length=80)
    slug = models.SlugField(max_length=90)
    type = models.CharField(max_length=15, choices=TYPES, default="exercise")

    class Meta(BaseModel.Meta):
        unique_together = [("slug", "type")]

    def __str__(self):
        return f"{self.name} ({self.type})"


class Exercise(BaseModel):
    name = models.CharField(max_length=140)
    slug = models.SlugField(max_length=160, unique=True, db_index=True)
    description = models.TextField(blank=True)
    instructions = models.TextField(blank=True)
    level = models.CharField(max_length=15, choices=LEVELS, default="beginner", db_index=True)
    category = models.ForeignKey(Category, null=True, blank=True, on_delete=models.SET_NULL, related_name="exercises")
    muscle_groups = models.ManyToManyField(MuscleGroup, related_name="exercises", blank=True)
    equipment = models.ManyToManyField(Equipment, related_name="exercises", blank=True)
    default_sets = models.PositiveIntegerField(default=3)
    default_reps = models.PositiveIntegerField(default=12)
    default_duration_s = models.PositiveIntegerField(null=True, blank=True)
    default_rest_s = models.PositiveIntegerField(default=60)
    video_url = models.URLField(blank=True)
    image = models.ImageField(upload_to="exercises/", null=True, blank=True)
    safety_tips = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True,
                                   on_delete=models.SET_NULL, related_name="created_exercises")

    def __str__(self):
        return self.name
