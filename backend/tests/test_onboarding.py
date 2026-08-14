import pytest

pytestmark = pytest.mark.django_db


def test_onboarding_creates_profile_and_goals(auth_api):
    payload = {"first_name": "Tam", "age": 28, "gender": "male", "height_cm": 178,
               "weight_kg": 75, "fitness_level": "intermediate", "goal_type": "gain_muscle",
               "sessions_per_week": 4, "session_duration_min": 60, "activity_level": "active"}
    r = auth_api.post("/api/onboarding/", payload, format="json")
    assert r.status_code == 201
    est = r.json()["estimates"]
    assert est["target_calories"] > 0
    # dashboard reflète l'objectif
    d = auth_api.get("/api/dashboard/")
    assert d.status_code == 200
    assert d.json()["onboarding_completed"] is True
