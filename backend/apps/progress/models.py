"""Suivi du poids, des mensurations et des photos de progression."""
from django.conf import settings
from django.db import models

from core.models import BaseModel
from core.utils.validators import validate_image_size


class ProgressRecord(BaseModel):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="progress_records")
    date = models.DateField(db_index=True)
    weight_kg = models.FloatField()
    notes = models.CharField(max_length=255, blank=True)

    class Meta(BaseModel.Meta):
        indexes = [models.Index(fields=["user", "date"])]
        unique_together = [("user", "date")]


class BodyMeasurement(BaseModel):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="measurements")
    date = models.DateField(db_index=True)
    waist_cm = models.FloatField(null=True, blank=True)
    arm_cm = models.FloatField(null=True, blank=True)
    chest_cm = models.FloatField(null=True, blank=True)
    thigh_cm = models.FloatField(null=True, blank=True)
    hip_cm = models.FloatField(null=True, blank=True)

    class Meta(BaseModel.Meta):
        indexes = [models.Index(fields=["user", "date"])]


class ProgressPhoto(BaseModel):
    ANGLES = [("front", "Face"), ("side", "Profil"), ("back", "Dos")]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="progress_photos")
    date = models.DateField()
    image = models.ImageField(upload_to="progress/", validators=[validate_image_size])
    angle = models.CharField(max_length=10, choices=ANGLES, default="front")
    is_private = models.BooleanField(default=True)
