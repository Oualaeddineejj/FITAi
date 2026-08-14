from django.contrib.auth import get_user_model
from rest_framework import permissions, viewsets
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.accounts.models import Permission, Role
from core.permissions import IsAdminRole
from .models import ActivityLog, ContactMessage, Plan, Subscription, Testimonial
from .serializers import (
    ActivityLogSerializer, AdminUserSerializer, ContactMessageSerializer,
    PermissionSerializer, PlanSerializer, RoleSerializer, TestimonialSerializer,
)

User = get_user_model()


class AdminDashboardView(APIView):
    """Statistiques générales du back office."""
    permission_classes = [IsAdminRole]

    def get(self, request):
        from apps.workouts.models import WorkoutSession, TrainingProgram
        from apps.nutrition.models import Meal
        from django.utils import timezone
        from datetime import timedelta

        active_since = timezone.now() - timedelta(days=30)
        return Response({
            "users_total": User.objects.count(),
            "users_active": User.objects.filter(last_login__gte=active_since).count(),
            "sessions_completed": WorkoutSession.objects.filter(status="completed").count(),
            "programs_active": TrainingProgram.objects.filter(is_published=True).count(),
            "meals_logged": Meal.objects.count(),
        })


class AdminUserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all().order_by("-date_joined")
    serializer_class = AdminUserSerializer
    permission_classes = [IsAdminRole]
    search_fields = ["email", "first_name", "last_name"]
    filterset_fields = ["is_active", "is_staff"]


class RoleViewSet(viewsets.ModelViewSet):
    queryset = Role.objects.prefetch_related("permissions")
    serializer_class = RoleSerializer
    permission_classes = [IsAdminRole]


class PermissionViewSet(viewsets.ModelViewSet):
    queryset = Permission.objects.all()
    serializer_class = PermissionSerializer
    permission_classes = [IsAdminRole]


class ActivityLogViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = ActivityLog.objects.all()
    serializer_class = ActivityLogSerializer
    permission_classes = [IsAdminRole]


class PlanViewSet(viewsets.ModelViewSet):
    queryset = Plan.objects.all()
    serializer_class = PlanSerializer
    permission_classes = [permissions.AllowAny]  # visible sur la page Pricing

    def get_permissions(self):
        if self.action in ["list", "retrieve"]:
            return [permissions.AllowAny()]
        return [IsAdminRole()]


class TestimonialViewSet(viewsets.ModelViewSet):
    queryset = Testimonial.objects.filter(is_published=True)
    serializer_class = TestimonialSerializer

    def get_permissions(self):
        if self.action in ["list", "retrieve"]:
            return [permissions.AllowAny()]
        return [IsAdminRole()]


class ContactMessageViewSet(viewsets.ModelViewSet):
    queryset = ContactMessage.objects.all()
    serializer_class = ContactMessageSerializer

    def get_permissions(self):
        if self.action == "create":
            return [permissions.AllowAny()]
        return [IsAdminRole()]
