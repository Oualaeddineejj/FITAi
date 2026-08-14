from rest_framework import serializers

from apps.exercises.models import Equipment
from .models import FitnessGoal, NutritionGoal, UserProfile


class UserProfileSerializer(serializers.ModelSerializer):
    equipment_ids = serializers.PrimaryKeyRelatedField(
        source="available_equipment", queryset=Equipment.objects.all(),
        many=True, required=False,
    )

    class Meta:
        model = UserProfile
        exclude = ["user"]
        read_only_fields = ["id", "onboarding_completed", "created_at", "updated_at"]


class FitnessGoalSerializer(serializers.ModelSerializer):
    class Meta:
        model = FitnessGoal
        exclude = ["user"]


class NutritionGoalSerializer(serializers.ModelSerializer):
    class Meta:
        model = NutritionGoal
        exclude = ["user"]


class OnboardingSerializer(serializers.Serializer):
    """Payload des 12 étapes d'onboarding."""
    first_name = serializers.CharField(max_length=80)
    age = serializers.IntegerField(min_value=10, max_value=100)
    gender = serializers.ChoiceField(choices=["male", "female", "other"])
    height_cm = serializers.FloatField(min_value=100, max_value=250)
    weight_kg = serializers.FloatField(min_value=30, max_value=300)
    fitness_level = serializers.ChoiceField(choices=["beginner", "intermediate", "advanced"])
    goal_type = serializers.ChoiceField(choices=[
        "lose_weight", "maintain_weight", "gain_weight", "gain_muscle",
        "gain_strength", "improve_endurance", "improve_fitness",
    ])
    sessions_per_week = serializers.IntegerField(min_value=1, max_value=14)
    session_duration_min = serializers.IntegerField(min_value=10, max_value=180)
    equipment_ids = serializers.ListField(child=serializers.UUIDField(), required=False, default=list)
    sport_preferences = serializers.ListField(child=serializers.CharField(), required=False, default=list)
    constraints = serializers.ListField(child=serializers.CharField(), required=False, default=list)
    activity_level = serializers.ChoiceField(
        choices=["sedentary", "light", "moderate", "active", "very_active"],
        required=False, default="light",
    )


class FitnessCalcSerializer(serializers.Serializer):
    weight_kg = serializers.FloatField()
    height_cm = serializers.FloatField()
    age = serializers.IntegerField()
    gender = serializers.ChoiceField(choices=["male", "female", "other"])
    activity_level = serializers.ChoiceField(
        choices=["sedentary", "light", "moderate", "active", "very_active"], default="light")
    goal_type = serializers.CharField(default="maintain_weight")
