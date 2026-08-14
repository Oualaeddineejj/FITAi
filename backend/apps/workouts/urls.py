from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import (
    GenerateProgramView, ProgramViewSet, WorkoutSessionViewSet, WorkoutViewSet,
)

router = DefaultRouter()
router.register("programs", ProgramViewSet, basename="program")
router.register("workouts", WorkoutViewSet, basename="workout")
router.register("workout-sessions", WorkoutSessionViewSet, basename="workoutsession")

urlpatterns = [
    path("programs/generate/", GenerateProgramView.as_view(), name="program_generate"),
] + router.urls
