"""
FitnessCalculator — moteur de calculs (ESTIMATIONS uniquement).

⚠️ Ces valeurs sont des estimations et ne remplacent pas l'avis d'un
professionnel de santé. FITAI n'est pas un dispositif médical.

Méthodes basées sur des formules reconnues :
- IMC : poids / taille²
- Métabolisme de base : Mifflin-St Jeor
- Dépense énergétique : MB × facteur d'activité
- Objectif calorique : ajusté selon l'objectif
- Macros : répartition selon l'objectif
"""
from dataclasses import dataclass, asdict

ACTIVITY_FACTORS = {
    "sedentary": 1.2,
    "light": 1.375,
    "moderate": 1.55,
    "active": 1.725,
    "very_active": 1.9,
}

# Ajustement calorique (kcal/jour) selon l'objectif.
GOAL_CALORIE_ADJUSTMENT = {
    "lose_weight": -400,
    "maintain_weight": 0,
    "gain_weight": 300,
    "gain_muscle": 250,
    "gain_strength": 200,
    "improve_endurance": 0,
    "improve_fitness": 0,
}

# Répartition des macronutriments (protéines, glucides, lipides) en %.
GOAL_MACRO_SPLIT = {
    "lose_weight": (0.40, 0.35, 0.25),
    "maintain_weight": (0.30, 0.45, 0.25),
    "gain_weight": (0.25, 0.50, 0.25),
    "gain_muscle": (0.35, 0.45, 0.20),
    "gain_strength": (0.30, 0.45, 0.25),
    "improve_endurance": (0.25, 0.55, 0.20),
    "improve_fitness": (0.30, 0.45, 0.25),
}


@dataclass
class FitnessEstimates:
    bmi: float
    bmi_category: str
    bmr: float          # métabolisme de base (kcal)
    tdee: float         # dépense énergétique quotidienne estimée (kcal)
    target_calories: float
    protein_g: float
    carbs_g: float
    fat_g: float
    disclaimer: str = (
        "Estimations non médicales. Consultez un professionnel de santé "
        "avant tout changement important d'alimentation ou d'entraînement."
    )

    def to_dict(self):
        return asdict(self)


class FitnessCalculator:
    @staticmethod
    def bmi(weight_kg: float, height_cm: float) -> float:
        h = height_cm / 100
        return round(weight_kg / (h * h), 1) if h else 0.0

    @staticmethod
    def bmi_category(bmi: float) -> str:
        if bmi < 18.5:
            return "insuffisance_ponderale"
        if bmi < 25:
            return "corpulence_normale"
        if bmi < 30:
            return "surpoids"
        return "obesite"

    @staticmethod
    def bmr(weight_kg: float, height_cm: float, age: int, gender: str) -> float:
        # Mifflin-St Jeor
        base = 10 * weight_kg + 6.25 * height_cm - 5 * age
        base += 5 if gender == "male" else -161
        return round(base, 0)

    @classmethod
    def tdee(cls, bmr: float, activity_level: str) -> float:
        return round(bmr * ACTIVITY_FACTORS.get(activity_level, 1.375), 0)

    @classmethod
    def estimate(cls, *, weight_kg, height_cm, age, gender,
                 activity_level, goal_type) -> FitnessEstimates:
        bmi = cls.bmi(weight_kg, height_cm)
        bmr = cls.bmr(weight_kg, height_cm, age, gender)
        tdee = cls.tdee(bmr, activity_level)
        target = tdee + GOAL_CALORIE_ADJUSTMENT.get(goal_type, 0)

        p_pct, c_pct, f_pct = GOAL_MACRO_SPLIT.get(goal_type, (0.30, 0.45, 0.25))
        protein_g = round((target * p_pct) / 4)   # 4 kcal/g
        carbs_g = round((target * c_pct) / 4)      # 4 kcal/g
        fat_g = round((target * f_pct) / 9)        # 9 kcal/g

        return FitnessEstimates(
            bmi=bmi,
            bmi_category=cls.bmi_category(bmi),
            bmr=bmr,
            tdee=tdee,
            target_calories=round(target),
            protein_g=protein_g,
            carbs_g=carbs_g,
            fat_g=fat_g,
        )
