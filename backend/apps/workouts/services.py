"""ProgramGeneratorService — moteur à règles (remplaçable par du ML plus tard)."""
import random

from apps.exercises.models import Exercise
from .models import TrainingProgram, Workout, WorkoutExercise

# Répartition indicative des groupes musculaires selon l'objectif.
GOAL_FOCUS = {
    "lose_weight": ["Jambes", "Dos", "Pectoraux", "Abdominaux"],
    "gain_muscle": ["Pectoraux", "Dos", "Jambes", "Épaules", "Biceps", "Triceps"],
    "gain_strength": ["Jambes", "Dos", "Pectoraux"],
    "improve_endurance": ["Jambes", "Abdominaux", "Dos"],
}
SETS_BY_LEVEL = {"beginner": (3, 12), "intermediate": (4, 10), "advanced": (5, 8)}


class ProgramGeneratorService:
    @staticmethod
    def generate(user, profile, goal_type):
        """Crée un programme personnalisé selon le profil (règles simples)."""
        level = profile.fitness_level or "beginner"
        sessions = profile.sessions_per_week or 3
        sets, reps = SETS_BY_LEVEL.get(level, (3, 12))

        program = TrainingProgram.objects.create(
            name=f"Programme {goal_type} — {level}",
            description="Programme généré automatiquement selon ton profil.",
            goal_type=goal_type, level=level, duration_weeks=4,
            sessions_per_week=sessions, owner=user, is_published=True,
        )

        equipment_ids = list(profile.available_equipment.values_list("id", flat=True))
        for i in range(sessions):
            workout = Workout.objects.create(
                name=f"Séance {i + 1}", objective=goal_type, level=level,
                estimated_duration_min=profile.session_duration_min or 45,
                program=program, order_in_program=i,
            )
            qs = Exercise.objects.filter(is_active=True, level__in=_levels_up_to(level))
            if equipment_ids:
                qs = qs.filter(equipment__id__in=equipment_ids).distinct()
            chosen = list(qs.order_by("?")[:6]) if qs.exists() else []
            for order, ex in enumerate(chosen):
                WorkoutExercise.objects.create(
                    workout=workout, exercise=ex, order=order,
                    sets=sets, reps=reps, rest_s=ex.default_rest_s,
                )
        return program


def _levels_up_to(level):
    order = ["beginner", "intermediate", "advanced"]
    return order[: order.index(level) + 1] if level in order else order
