from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from core.services.fitness_calculator import FitnessCalculator
from .models import UserProfile
from .serializers import (
    FitnessCalcSerializer, OnboardingSerializer, UserProfileSerializer,
)
from .services import OnboardingService


class ProfileView(APIView):
    def get(self, request):
        profile, _ = UserProfile.objects.get_or_create(user=request.user)
        return Response(UserProfileSerializer(profile).data)

    def put(self, request):
        profile, _ = UserProfile.objects.get_or_create(user=request.user)
        s = UserProfileSerializer(profile, data=request.data, partial=True)
        s.is_valid(raise_exception=True)
        s.save()
        return Response(s.data)


class OnboardingView(APIView):
    def post(self, request):
        s = OnboardingSerializer(data=request.data)
        s.is_valid(raise_exception=True)
        profile, est = OnboardingService.complete(request.user, s.validated_data)
        return Response(
            {"profile": UserProfileSerializer(profile).data, "estimates": est.to_dict()},
            status=status.HTTP_201_CREATED,
        )


class FitnessCalcView(APIView):
    """Estimations fitness (IMC, MB, DEJ, calories, macros) — non médical."""
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        s = FitnessCalcSerializer(data=request.data)
        s.is_valid(raise_exception=True)
        est = FitnessCalculator.estimate(**s.validated_data)
        return Response(est.to_dict())


class DashboardView(APIView):
    """Agrège les données du tableau de bord utilisateur."""
    def get(self, request):
        from datetime import date, timedelta
        from apps.profiles.models import FitnessGoal, NutritionGoal
        from apps.workouts.models import WorkoutSession
        from apps.nutrition.models import Meal
        from apps.progress.models import ProgressRecord

        user = request.user
        profile, _ = UserProfile.objects.get_or_create(user=user)
        goal = FitnessGoal.objects.filter(user=user, is_active=True).first()
        ngoal = NutritionGoal.objects.filter(user=user, is_active=True).first()
        today = date.today()

        meals = Meal.objects.filter(user=user, date=today)
        consumed = sum(m.total_calories for m in meals)
        last_weight = ProgressRecord.objects.filter(user=user).order_by("-date").first()

        week_ago = today - timedelta(days=7)
        sessions_week = WorkoutSession.objects.filter(
            user=user, status="completed", completed_at__date__gte=week_ago).count()
        total_sessions = WorkoutSession.objects.filter(user=user, status="completed").count()

        # Streak (jours consécutifs avec séance terminée)
        done_dates = set(WorkoutSession.objects.filter(user=user, status="completed")
                         .values_list("completed_at__date", flat=True))
        streak, d = 0, today
        while d in done_dates:
            streak += 1
            d -= timedelta(days=1)

        # Courbe de poids (30 derniers points)
        weights = list(ProgressRecord.objects.filter(user=user)
                       .order_by("date").values("date", "weight_kg")[:30])

        return Response({
            "first_name": profile.first_name,
            "goal": goal.get_goal_type_display() if goal else None,
            "current_weight": last_weight.weight_kg if last_weight else profile.weight_kg,
            "weight_series": weights,
            "target_calories": ngoal.daily_calories if ngoal else None,
            "consumed_calories": consumed,
            "macros_target": {
                "protein_g": ngoal.protein_g if ngoal else None,
                "carbs_g": ngoal.carbs_g if ngoal else None,
                "fat_g": ngoal.fat_g if ngoal else None,
            } if ngoal else None,
            "macros_consumed": {
                "protein_g": sum(m.total_protein_g for m in meals),
                "carbs_g": sum(m.total_carbs_g for m in meals),
                "fat_g": sum(m.total_fat_g for m in meals),
            },
            "sessions_this_week": sessions_week,
            "total_sessions": total_sessions,
            "streak": streak,
            "onboarding_completed": profile.onboarding_completed,
        })
