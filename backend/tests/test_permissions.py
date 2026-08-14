import pytest

pytestmark = pytest.mark.django_db


def test_admin_dashboard_forbidden_for_normal_user(auth_api):
    assert auth_api.get("/api/admin-api/dashboard/").status_code == 403


def test_user_cannot_see_others_meals(auth_api, api):
    from django.contrib.auth import get_user_model
    other = get_user_model().objects.create_user(email="o@o.com", password="StrongPass123")
    # crée un repas pour l'utilisateur courant
    auth_api.post("/api/meals/", {"date": "2026-01-01", "meal_type": "lunch"}, format="json")
    # un autre utilisateur ne voit pas ce repas
    r = api.post("/api/auth/login/", {"email": "o@o.com", "password": "StrongPass123"}, format="json")
    api.credentials(HTTP_AUTHORIZATION=f"Bearer {r.json()['access']}")
    assert api.get("/api/meals/").json()["count"] == 0
