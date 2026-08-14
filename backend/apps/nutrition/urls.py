from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import FoodViewSet, MealAnalyzeView, MealViewSet, NutritionSummaryView

router = DefaultRouter()
router.register("foods", FoodViewSet, basename="food")
router.register("meals", MealViewSet, basename="meal")

urlpatterns = [
    path("food/analyze/", MealAnalyzeView.as_view(), name="meal_analyze"),
    path("nutrition/summary/", NutritionSummaryView.as_view(), name="nutrition_summary"),
] + router.urls
