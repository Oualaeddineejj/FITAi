"""Construit le contexte de profil autorisé transmis à l'IA (minimisation)."""
from apps.profiles.models import FitnessGoal, NutritionGoal, UserProfile


def build_user_context(user) -> dict:
    profile = UserProfile.objects.filter(user=user).first()
    goal = FitnessGoal.objects.filter(user=user, is_active=True).first()
    ngoal = NutritionGoal.objects.filter(user=user, is_active=True).first()
    if not profile:
        return {}
    return {
        "prenom": profile.first_name,
        "niveau": profile.fitness_level,
        "objectif": goal.goal_type if goal else None,
        "seances_par_semaine": profile.sessions_per_week,
        "duree_seance_min": profile.session_duration_min,
        "calories_cibles": ngoal.daily_calories if ngoal else None,
        "proteines_g": ngoal.protein_g if ngoal else None,
    }
