from django.utils import timezone
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.profiles.models import FitnessGoal, UserProfile
from .models import TrainingProgram, Workout, WorkoutSession
from .serializers import (
    TrainingProgramSerializer, WorkoutSerializer, WorkoutSessionSerializer,
)
from .services import ProgramGeneratorService


class ProgramViewSet(viewsets.ModelViewSet):
    serializer_class = TrainingProgramSerializer

    def get_queryset(self):
        from django.db.models import Q
        return TrainingProgram.objects.filter(
            Q(owner=self.request.user) | Q(is_public=True, is_published=True)
        ).prefetch_related("workouts__items__exercise")

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user, created_by=self.request.user)


class GenerateProgramView(APIView):
    def post(self, request):
        profile, _ = UserProfile.objects.get_or_create(user=request.user)
        goal = FitnessGoal.objects.filter(user=request.user, is_active=True).first()
        goal_type = goal.goal_type if goal else "improve_fitness"
        program = ProgramGeneratorService.generate(request.user, profile, goal_type)
        return Response(TrainingProgramSerializer(program).data, status=status.HTTP_201_CREATED)


class WorkoutViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = WorkoutSerializer

    def get_queryset(self):
        return Workout.objects.filter(
            program__owner=self.request.user
        ).prefetch_related("items__exercise")


class WorkoutSessionViewSet(viewsets.ModelViewSet):
    serializer_class = WorkoutSessionSerializer

    def get_queryset(self):
        return WorkoutSession.objects.filter(user=self.request.user).prefetch_related("performances")

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=True, methods=["post"])
    def complete(self, request, pk=None):
        session = self.get_object()
        session.status = "completed"
        session.completed_at = timezone.now()
        # Volume estimé = somme(reps × poids) des performances
        vol = sum(p.reps_done * p.weight_used for p in session.performances.all())
        session.estimated_volume = vol
        session.save(update_fields=["status", "completed_at", "estimated_volume", "updated_at"])
        return Response(WorkoutSessionSerializer(session).data)
