from rest_framework import serializers
from .models import BodyMeasurement, ProgressPhoto, ProgressRecord


class ProgressRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProgressRecord
        fields = ["id", "date", "weight_kg", "notes"]


class BodyMeasurementSerializer(serializers.ModelSerializer):
    class Meta:
        model = BodyMeasurement
        fields = ["id", "date", "waist_cm", "arm_cm", "chest_cm", "thigh_cm", "hip_cm"]


class ProgressPhotoSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProgressPhoto
        fields = ["id", "date", "image", "angle", "is_private"]
