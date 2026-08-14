from datetime import date

from rest_framework import viewsets
from rest_framework.parsers import FormParser, MultiPartParser
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Food, Meal
from .serializers import (
    FoodSerializer, MealPhotoSerializer, MealSerializer,
)
from .services import MealPhotoAnalysisService


class FoodViewSet(viewsets.ModelViewSet):
    queryset = Food.objects.all()
    serializer_class = FoodSerializer
    search_fields = ["name", "brand"]
    ordering_fields = ["name", "calories"]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)


class MealViewSet(viewsets.ModelViewSet):
    serializer_class = MealSerializer

    def get_queryset(self):
        qs = Meal.objects.filter(user=self.request.user).prefetch_related("items")
        day = self.request.query_params.get("date")
        if day:
            qs = qs.filter(date=day)
        return qs


class MealAnalyzeView(APIView):
    """POST /api/food/analyze/ — renvoie des estimations à confirmer par l'utilisateur."""
    parser_classes = [MultiPartParser, FormParser]

    def post(self, request):
        s = MealPhotoSerializer(data=request.data)
        s.is_valid(raise_exception=True)
        data = MealPhotoAnalysisService.analyze(s.validated_data["image"])
        return Response(data)


class NutritionSummaryView(APIView):
    """Tableau de bord nutritionnel du jour."""
    def get(self, request):
        day = request.query_params.get("date", str(date.today()))
        meals = Meal.objects.filter(user=request.user, date=day)
        totals = {
            "date": day,
            "calories": sum(m.total_calories for m in meals),
            "protein_g": sum(m.total_protein_g for m in meals),
            "carbs_g": sum(m.total_carbs_g for m in meals),
            "fat_g": sum(m.total_fat_g for m in meals),
            "meals_count": meals.count(),
        }
        return Response(totals)
