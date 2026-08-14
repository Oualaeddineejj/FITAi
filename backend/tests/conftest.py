import pytest
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient


@pytest.fixture
def api():
    return APIClient()


@pytest.fixture
def user(db):
    return get_user_model().objects.create_user(email="t@test.com", password="StrongPass123", first_name="Tam")


@pytest.fixture
def auth_api(api, user):
    r = api.post("/api/auth/login/", {"email": "t@test.com", "password": "StrongPass123"}, format="json")
    api.credentials(HTTP_AUTHORIZATION=f"Bearer {r.json()['access']}")
    return api
