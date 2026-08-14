from django.contrib.contenttypes.models import ContentType
from rest_framework import serializers
from .models import Favorite

ALLOWED = {"exercise": ("exercises", "exercise"), "workout": ("workouts", "workout"),
           "program": ("workouts", "trainingprogram"), "article": ("content", "article")}


class FavoriteSerializer(serializers.ModelSerializer):
    kind = serializers.ChoiceField(choices=list(ALLOWED.keys()), write_only=True)
    object_id = serializers.UUIDField()
    kind_display = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Favorite
        fields = ["id", "kind", "kind_display", "object_id", "created_at"]

    def get_kind_display(self, obj):
        return obj.content_type.model

    def create(self, validated_data):
        app_label, model = ALLOWED[validated_data.pop("kind")]
        ct = ContentType.objects.get(app_label=app_label, model=model)
        return Favorite.objects.create(
            user=self.context["request"].user, content_type=ct,
            object_id=validated_data["object_id"],
        )
