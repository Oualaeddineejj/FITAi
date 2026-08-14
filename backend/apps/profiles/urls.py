from django.urls import path
from .views import DashboardView, FitnessCalcView, OnboardingView, ProfileView

urlpatterns = [
    path("profile/", ProfileView.as_view(), name="profile"),
    path("onboarding/", OnboardingView.as_view(), name="onboarding"),
    path("fitness/calculate/", FitnessCalcView.as_view(), name="fitness_calculate"),
    path("dashboard/", DashboardView.as_view(), name="dashboard"),
]
