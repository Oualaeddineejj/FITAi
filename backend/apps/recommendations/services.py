"""Génère des recommandations à partir des données disponibles (règles simples)."""
from datetime import timedelta

from django.utils import timezone

from apps.profiles.models import FitnessGoal, UserProfile
from apps.workouts.models import WorkoutSession
from .models import Recommendation


class RecommendationService:
    @staticmethod
    def refresh(user):
        Recommendation.objects.filter(user=user, status="new").delete()
        recs = []
        profile = UserProfile.objects.filter(user=user).first()
        goal = FitnessGoal.objects.filter(user=user, is_active=True).first()

        # Rappel d'entraînement si aucune séance depuis 3 jours
        last = WorkoutSession.objects.filter(user=user, status="completed").order_by("-completed_at").first()
        if not last or (last.completed_at and last.completed_at < timezone.now() - timedelta(days=3)):
            recs.append(Recommendation(
                user=user, type="reminder", title="Il est temps de bouger 💪",
                body="Tu n'as pas terminé de séance récemment. Reprends en douceur aujourd'hui.",
            ))
        if goal:
            recs.append(Recommendation(
                user=user, type="weekly_goal",
                title="Objectif de la semaine",
                body=f"Vise {profile.sessions_per_week if profile else 3} séances cette semaine "
                     f"pour ton objectif : {goal.get_goal_type_display()}.",
            ))
        recs.append(Recommendation(
            user=user, type="nutrition", title="Conseil nutrition",
            body="Répartis tes protéines sur la journée pour soutenir la récupération. (Estimation générale.)",
        ))
        Recommendation.objects.bulk_create(recs)
        return Recommendation.objects.filter(user=user, status="new")
