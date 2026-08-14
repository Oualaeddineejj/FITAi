"""Vues d'authentification : register, login (JWT), me, email, reset, password."""
from django.contrib.auth import get_user_model
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.views import TokenObtainPairView

from .models import EmailVerificationToken, PasswordResetToken
from .serializers import (
    ChangePasswordSerializer, EmailTokenObtainPairSerializer, EmailVerifySerializer,
    PasswordResetConfirmSerializer, PasswordResetRequestSerializer, RegisterSerializer,
    UserSerializer,
)
from .services import AuthService
from .tasks import send_email_task

User = get_user_model()


class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

    def perform_create(self, serializer):
        user = serializer.save()
        token = AuthService.create_email_token(user)
        send_email_task.delay(
            "Bienvenue sur FITAI — vérifie ton email",
            f"Ton code de vérification : {token.token}",
            user.email,
        )


class LoginView(TokenObtainPairView):
    serializer_class = EmailTokenObtainPairSerializer
    permission_classes = [permissions.AllowAny]


class MeView(generics.RetrieveUpdateAPIView):
    serializer_class = UserSerializer

    def get_object(self):
        return self.request.user


class LogoutView(APIView):
    def post(self, request):
        # Avec JWT stateless : le client supprime ses tokens. (Blacklist possible en option.)
        return Response({"detail": "Déconnecté."}, status=status.HTTP_200_OK)


class VerifyEmailView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        s = EmailVerifySerializer(data=request.data)
        s.is_valid(raise_exception=True)
        try:
            token = EmailVerificationToken.objects.get(token=s.validated_data["token"])
        except EmailVerificationToken.DoesNotExist:
            return Response({"detail": "Jeton invalide."}, status=400)
        if not token.is_valid():
            return Response({"detail": "Jeton expiré."}, status=400)
        token.used = True
        token.save(update_fields=["used"])
        token.user.is_email_verified = True
        token.user.save(update_fields=["is_email_verified"])
        return Response({"detail": "Email vérifié."})


class PasswordResetRequestView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        s = PasswordResetRequestSerializer(data=request.data)
        s.is_valid(raise_exception=True)
        user = User.objects.filter(email=s.validated_data["email"]).first()
        if user:
            token = AuthService.create_reset_token(user)
            send_email_task.delay(
                "FITAI — réinitialisation du mot de passe",
                f"Ton code de réinitialisation : {token.token}",
                user.email,
            )
        # Réponse identique qu'il existe ou non (anti-énumération).
        return Response({"detail": "Si le compte existe, un email a été envoyé."})


class PasswordResetConfirmView(APIView):
    permission_classes = [permissions.AllowAny]

    def post(self, request):
        s = PasswordResetConfirmSerializer(data=request.data)
        s.is_valid(raise_exception=True)
        try:
            token = PasswordResetToken.objects.get(token=s.validated_data["token"])
        except PasswordResetToken.DoesNotExist:
            return Response({"detail": "Jeton invalide."}, status=400)
        if not token.is_valid():
            return Response({"detail": "Jeton expiré."}, status=400)
        token.user.set_password(s.validated_data["new_password"])
        token.user.save(update_fields=["password"])
        token.used = True
        token.save(update_fields=["used"])
        return Response({"detail": "Mot de passe réinitialisé."})


class ChangePasswordView(APIView):
    def post(self, request):
        s = ChangePasswordSerializer(data=request.data)
        s.is_valid(raise_exception=True)
        user = request.user
        if not user.check_password(s.validated_data["old_password"]):
            return Response({"detail": "Ancien mot de passe incorrect."}, status=400)
        user.set_password(s.validated_data["new_password"])
        user.save(update_fields=["password"])
        return Response({"detail": "Mot de passe modifié."})


class DeleteAccountView(APIView):
    """RGPD — suppression du compte et cascade des données personnelles."""
    def delete(self, request):
        request.user.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
