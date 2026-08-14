from rest_framework.routers import DefaultRouter
from .views import CategoryViewSet, EquipmentViewSet, ExerciseViewSet, MuscleGroupViewSet

router = DefaultRouter()
router.register("exercises", ExerciseViewSet, basename="exercise")
router.register("muscle-groups", MuscleGroupViewSet, basename="musclegroup")
router.register("equipment", EquipmentViewSet, basename="equipment")
router.register("categories", CategoryViewSet, basename="category")
urlpatterns = router.urls
