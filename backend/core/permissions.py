"""Permissions réutilisables."""
from rest_framework import permissions


class IsOwner(permissions.BasePermission):
    """N'autorise l'accès qu'au propriétaire de l'objet (champ `user`)."""
    owner_field = "user"

    def has_object_permission(self, request, view, obj):
        owner = getattr(obj, getattr(view, "owner_field", self.owner_field), None)
        return owner == request.user


class IsAdminRole(permissions.BasePermission):
    """Réservé aux comptes staff / rôle administrateur."""
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and request.user.is_staff)


class HasModulePermission(permissions.BasePermission):
    """Vérifie une permission de module (RBAC) via le rôle de l'utilisateur.

    La vue doit définir `required_permission = "module.action"`.
    """
    def has_permission(self, request, view):
        code = getattr(view, "required_permission", None)
        user = request.user
        if not (user and user.is_authenticated):
            return False
        if user.is_superuser:
            return True
        if code is None:
            return True
        role = getattr(user, "role", None)
        if role is None:
            return False
        return role.permissions.filter(code=code).exists()
