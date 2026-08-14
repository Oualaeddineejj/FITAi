from django.contrib.auth import get_user_model
from rest_framework import serializers

from apps.accounts.models import Permission, Role
from .models import ActivityLog, ContactMessage, Plan, Subscription, Testimonial

User = get_user_model()


class AdminUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "email", "first_name", "last_name", "is_active",
                  "is_staff", "is_email_verified", "date_joined", "last_login", "role"]
        read_only_fields = ["date_joined", "last_login"]


class PermissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Permission
        fields = ["id", "code", "label", "module"]


class RoleSerializer(serializers.ModelSerializer):
    permissions = PermissionSerializer(many=True, read_only=True)
    permission_ids = serializers.PrimaryKeyRelatedField(
        source="permissions", queryset=Permission.objects.all(), many=True, write_only=True, required=False)

    class Meta:
        model = Role
        fields = ["id", "name", "description", "permissions", "permission_ids"]


class ActivityLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = ActivityLog
        fields = ["id", "user", "action", "entity_type", "entity_id", "metadata", "ip_address", "created_at"]


class PlanSerializer(serializers.ModelSerializer):
    class Meta:
        model = Plan
        fields = "__all__"


class TestimonialSerializer(serializers.ModelSerializer):
    class Meta:
        model = Testimonial
        fields = "__all__"


class ContactMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = "__all__"
        read_only_fields = ["is_handled"]
