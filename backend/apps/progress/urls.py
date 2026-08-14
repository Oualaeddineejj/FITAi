from rest_framework.routers import DefaultRouter
from .views import BodyMeasurementViewSet, ProgressPhotoViewSet, ProgressRecordViewSet

router = DefaultRouter()
router.register("progress", ProgressRecordViewSet, basename="progress")
router.register("measurements", BodyMeasurementViewSet, basename="measurement")
router.register("progress-photos", ProgressPhotoViewSet, basename="progressphoto")
urlpatterns = router.urls
