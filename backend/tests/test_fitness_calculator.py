from core.services.fitness_calculator import FitnessCalculator


def test_bmi():
    assert FitnessCalculator.bmi(80, 180) == 24.7


def test_bmi_categories():
    assert FitnessCalculator.bmi_category(17) == "insuffisance_ponderale"
    assert FitnessCalculator.bmi_category(22) == "corpulence_normale"
    assert FitnessCalculator.bmi_category(27) == "surpoids"
    assert FitnessCalculator.bmi_category(32) == "obesite"


def test_bmr_mifflin():
    # Homme 80kg/180cm/25ans : 10*80+6.25*180-5*25+5 = 1805
    assert FitnessCalculator.bmr(80, 180, 25, "male") == 1805


def test_estimate_macros_sum_positive():
    e = FitnessCalculator.estimate(weight_kg=80, height_cm=180, age=25,
                                   gender="male", activity_level="moderate",
                                   goal_type="lose_weight")
    assert e.target_calories < e.tdee  # déficit pour perte de poids
    assert e.protein_g > 0 and e.carbs_g > 0 and e.fat_g > 0
    assert "non médical" in e.disclaimer.lower() or "professionnel" in e.disclaimer.lower()
