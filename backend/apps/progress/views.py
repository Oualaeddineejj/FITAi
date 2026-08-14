from rest_framework import viewsets
from rest_framework.parsers import FormParser, MultiPartParser

from .models import BodyMeasurement, ProgressPhoto, ProgressRecord
from .serializers import (
    BodyMeasurementSerializer, ProgressPhotoSerializer, ProgressRecordSerializer,
)


class _OwnedViewSet(viewsets.ModelViewSet):
    model = None

    def get_queryset(self):
        return self.model.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class ProgressRecordViewSet(_OwnedViewSet):
    model = ProgressRecord
    serializer_class = ProgressRecordSerializer
    ordering = ["-date"]


class BodyMeasurementViewSet(_OwnedViewSet):
    model = BodyMeasurement
    serializer_class = BodyMeasurementSerializer


class ProgressPhotoViewSet(_OwnedViewSet):
    model = ProgressPhoto
    serializer_class = ProgressPhotoSerializer
    parser_classes = [MultiPartParser, FormParser]
