"""Routeur racine de l'API FITAI."""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

api_v1 = [
    path("auth/", include("apps.accounts.urls")),
    path("", include("apps.profiles.urls")),
    path("", include("apps.exercises.urls")),
    path("", include("apps.workouts.urls")),
    path("", include("apps.nutrition.urls")),
    path("", include("apps.progress.urls")),
    path("", include("apps.ai.urls")),
    path("", include("apps.recommendations.urls")),
    path("", include("apps.notifications.urls")),
    path("", include("apps.favorites.urls")),
    path("", include("apps.content.urls")),
    path("admin-api/", include("apps.administration.urls")),
]

urlpatterns = [
    path("django-admin/", admin.site.urls),
    path("api/", include(api_v1)),
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="docs"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
