from rest_framework import serializers
from .models import Food, Meal, MealItem


class FoodSerializer(serializers.ModelSerializer):
    class Meta:
        model = Food
        fields = "__all__"
        read_only_fields = ["created_by", "is_verified"]


class MealItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = MealItem
        fields = ["id", "food", "food_name", "quantity_g", "calories",
                  "protein_g", "carbs_g", "fat_g"]


class MealItemInputSerializer(serializers.Serializer):
    food = serializers.UUIDField(required=False, allow_null=True)
    food_name = serializers.CharField()
    quantity_g = serializers.FloatField(default=100)
    calories = serializers.FloatField(default=0)
    protein_g = serializers.FloatField(default=0)
    carbs_g = serializers.FloatField(default=0)
    fat_g = serializers.FloatField(default=0)


class MealSerializer(serializers.ModelSerializer):
    items = MealItemSerializer(many=True, read_only=True)
    items_input = MealItemInputSerializer(many=True, write_only=True, required=False)

    class Meta:
        model = Meal
        fields = ["id", "date", "meal_type", "source", "total_calories",
                  "total_protein_g", "total_carbs_g", "total_fat_g", "notes",
                  "items", "items_input"]
        read_only_fields = ["total_calories", "total_protein_g", "total_carbs_g", "total_fat_g"]

    def create(self, validated_data):
        items = validated_data.pop("items_input", [])
        meal = Meal.objects.create(user=self.context["request"].user, **validated_data)
        for it in items:
            MealItem.objects.create(
                meal=meal, food_id=it.get("food"), food_name=it["food_name"],
                quantity_g=it["quantity_g"], calories=it["calories"],
                protein_g=it["protein_g"], carbs_g=it["carbs_g"], fat_g=it["fat_g"],
            )
        meal.recompute_totals()
        return meal


class MealPhotoSerializer(serializers.Serializer):
    image = serializers.ImageField()
