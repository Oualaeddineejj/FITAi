"""Données de démonstration (référentiels + compte admin local).

Usage : python manage.py seed_demo
⚠️ À utiliser uniquement en environnement local. Aucune vraie donnée personnelle.
"""
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.utils.text import slugify

from apps.exercises.models import Equipment, MuscleGroup
from apps.administration.models import Plan

User = get_user_model()

EQUIPMENT = ["Aucun matériel", "Haltères", "Barre", "Banc", "Machines", "Élastiques", "Équipement complet"]
MUSCLES = ["Pectoraux", "Dos", "Épaules", "Biceps", "Triceps", "Jambes", "Fessiers", "Abdominaux", "Mollets"]


class Command(BaseCommand):
    help = "Insère des données de démonstration (référentiels, plans, admin local)."

    def handle(self, *args, **options):
        for name in EQUIPMENT:
            Equipment.objects.get_or_create(slug=slugify(name), defaults={"name": name})
        for name in MUSCLES:
            MuscleGroup.objects.get_or_create(slug=slugify(name), defaults={"name": name})
        for name, price in [("Free", 0), ("Premium", 9.99)]:
            Plan.objects.get_or_create(slug=slugify(name), defaults={"name": name, "price_monthly": price})

        if not User.objects.filter(email="admin@fitai.local").exists():
            User.objects.create_superuser(email="admin@fitai.local", password="admin12345")
            self.stdout.write(self.style.SUCCESS("Admin local créé : admin@fitai.local / admin12345"))

        self.stdout.write(self.style.SUCCESS(
            f"Seed OK — {Equipment.objects.count()} équipements, "
            f"{MuscleGroup.objects.count()} groupes musculaires, {Plan.objects.count()} plans."
        ))
