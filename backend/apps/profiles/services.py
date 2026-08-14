"""OnboardingService — construit le profil sportif à partir des 12 étapes."""
from apps.exercises.models import Equipment
from core.services.fitness_calculator import FitnessCalculator
from .models import FitnessGoal, NutritionGoal, UserProfile


class OnboardingService:
    @staticmethod
    def complete(user, data: dict):
        profile, _ = UserProfile.objects.get_or_create(user=user)
        profile.first_name = data["first_name"]
        profile.age = data["age"]
        profile.gender = data["gender"]
        profile.height_cm = data["height_cm"]
        profile.weight_kg = data["weight_kg"]
        profile.fitness_level = data["fitness_level"]
        profile.activity_level = data.get("activity_level", "light")
        profile.sessions_per_week = data["sessions_per_week"]
        profile.session_duration_min = data["session_duration_min"]
        profile.sport_preferences = data.get("sport_preferences", [])
        profile.constraints = data.get("constraints", [])
        profile.onboarding_completed = True
        profile.save()

        if data.get("equipment_ids"):
            profile.available_equipment.set(
                Equipment.objects.filter(id__in=data["equipment_ids"])
            )

        # Objectif fitness actif (désactive les précédents)
        FitnessGoal.objects.filter(user=user, is_active=True).update(is_active=False)
        FitnessGoal.objects.create(user=user, goal_type=data["goal_type"], is_active=True)

        # Estimations + objectif nutritionnel
        est = FitnessCalculator.estimate(
            weight_kg=data["weight_kg"], height_cm=data["height_cm"], age=data["age"],
            gender=data["gender"], activity_level=profile.activity_level,
            goal_type=data["goal_type"],
        )
        NutritionGoal.objects.filter(user=user, is_active=True).update(is_active=False)
        NutritionGoal.objects.create(
            user=user, daily_calories=est.target_calories, protein_g=est.protein_g,
            carbs_g=est.carbs_g, fat_g=est.fat_g, is_active=True,
        )
        return profile, est
