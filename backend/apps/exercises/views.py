from rest_framework import permissions, viewsets

from core.permissions import IsAdminRole
from .models import Category, Equipment, Exercise, MuscleGroup
from .serializers import (
    CategorySerializer, EquipmentSerializer, ExerciseSerializer, MuscleGroupSerializer,
)


class ReadOrAdmin(permissions.BasePermission):
    """Lecture pour tout utilisateur authentifié ; écriture réservée aux admins."""
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return bool(request.user and request.user.is_authenticated)
        return bool(request.user and request.user.is_staff)


class MuscleGroupViewSet(viewsets.ModelViewSet):
    queryset = MuscleGroup.objects.all()
    serializer_class = MuscleGroupSerializer
    permission_classes = [ReadOrAdmin]


class EquipmentViewSet(viewsets.ModelViewSet):
    queryset = Equipment.objects.all()
    serializer_class = EquipmentSerializer
    permission_classes = [ReadOrAdmin]


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [ReadOrAdmin]


class ExerciseViewSet(viewsets.ModelViewSet):
    queryset = Exercise.objects.filter(is_active=True).prefetch_related("muscle_groups", "equipment")
    serializer_class = ExerciseSerializer
    permission_classes = [ReadOrAdmin]
    filterset_fields = ["level", "muscle_groups", "equipment", "category"]
    search_fields = ["name", "description"]
    ordering_fields = ["name", "created_at"]
