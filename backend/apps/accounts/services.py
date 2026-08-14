"""Logique métier d'authentification (jetons email / reset)."""
from datetime import timedelta

from django.utils import timezone

from .models import EmailVerificationToken, PasswordResetToken


class AuthService:
    @staticmethod
    def create_email_token(user):
        return EmailVerificationToken.objects.create(
            user=user, expires_at=timezone.now() + timedelta(days=2)
        )

    @staticmethod
    def create_reset_token(user):
        return PasswordResetToken.objects.create(
            user=user, expires_at=timezone.now() + timedelta(hours=2)
        )
