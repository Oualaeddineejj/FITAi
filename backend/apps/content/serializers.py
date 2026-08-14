from rest_framework import serializers
from .models import Article


class ArticleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Article
        fields = ["id", "title", "slug", "excerpt", "body", "type", "status",
                  "cover_image", "published_at", "created_at"]
        read_only_fields = ["author"]
