from rest_framework import permissions, viewsets

from .models import Article
from .serializers import ArticleSerializer


class ReadOrStaff(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True  # articles publiés = publics
        return bool(request.user and request.user.is_staff)


class ArticleViewSet(viewsets.ModelViewSet):
    serializer_class = ArticleSerializer
    permission_classes = [ReadOrStaff]
    lookup_field = "slug"
    search_fields = ["title", "excerpt", "body"]
    filterset_fields = ["type", "status"]

    def get_queryset(self):
        qs = Article.objects.all()
        if not (self.request.user.is_authenticated and self.request.user.is_staff):
            qs = qs.filter(status="published")
        return qs

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)
