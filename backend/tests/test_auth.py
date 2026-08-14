import pytest

pytestmark = pytest.mark.django_db


def test_register_and_login(api):
    r = api.post("/api/auth/register/", {"email": "a@b.com", "password": "StrongPass123", "first_name": "A"}, format="json")
    assert r.status_code == 201
    r = api.post("/api/auth/login/", {"email": "a@b.com", "password": "StrongPass123"}, format="json")
    assert r.status_code == 200 and "access" in r.json()


def test_me_requires_auth(api):
    assert api.get("/api/auth/me/").status_code == 401


def test_weak_password_rejected(api):
    r = api.post("/api/auth/register/", {"email": "c@d.com", "password": "123", "first_name": "C"}, format="json")
    assert r.status_code == 400
