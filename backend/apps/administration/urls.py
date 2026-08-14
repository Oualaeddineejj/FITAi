from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import (
    ActivityLogViewSet, AdminDashboardView, AdminUserViewSet, ContactMessageViewSet,
    PermissionViewSet, PlanViewSet, RoleViewSet, TestimonialViewSet,
)

router = DefaultRouter()
router.register("users", AdminUserViewSet, basename="admin-user")
router.register("roles", RoleViewSet, basename="role")
router.register("permissions", PermissionViewSet, basename="permission")
router.register("activity-logs", ActivityLogViewSet, basename="activitylog")
router.register("plans", PlanViewSet, basename="plan")
router.register("testimonials", TestimonialViewSet, basename="testimonial")
router.register("contact-messages", ContactMessageViewSet, basename="contactmessage")

urlpatterns = [
    path("dashboard/", AdminDashboardView.as_view(), name="admin_dashboard"),
] + router.urls
