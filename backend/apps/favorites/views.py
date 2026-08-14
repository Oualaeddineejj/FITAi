from rest_framework import mixins, viewsets
from .models import Favorite
from .serializers import FavoriteSerializer


class FavoriteViewSet(mixins.ListModelMixin, mixins.CreateModelMixin,
                      mixins.DestroyModelMixin, viewsets.GenericViewSet):
    serializer_class = FavoriteSerializer

    def get_queryset(self):
        return Favorite.objects.filter(user=self.request.user)
