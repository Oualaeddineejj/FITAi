from rest_framework import mixins, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Recommendation
from .serializers import RecommendationSerializer
from .services import RecommendationService


class RecommendationViewSet(mixins.ListModelMixin, mixins.UpdateModelMixin,
                            viewsets.GenericViewSet):
    serializer_class = RecommendationSerializer

    def get_queryset(self):
        return Recommendation.objects.filter(user=self.request.user)

    @action(detail=False, methods=["post"])
    def refresh(self, request):
        qs = RecommendationService.refresh(request.user)
        return Response(RecommendationSerializer(qs, many=True).data)
