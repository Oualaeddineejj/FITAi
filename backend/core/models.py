"""Modèles de base abstraits réutilisés dans toute l'application."""
import uuid

from django.db import models


class UUIDModel(models.Model):
    """Clé primaire UUID (non devinable, sûre pour les API publiques)."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    class Meta:
        abstract = True


class TimeStampedModel(models.Model):
    """Horodatage de création et de mise à jour."""
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class BaseModel(UUIDModel, TimeStampedModel):
    """Base commune : UUID + horodatage."""
    class Meta:
        abstract = True
        ordering = ["-created_at"]
