"""Back Office : journal d'activité, abonnements/plans, témoignages, messages de contact."""
from django.conf import settings
from django.db import models

from core.models import BaseModel


class ActivityLog(BaseModel):
    """Journal d'audit des actions administrateur."""
    user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True,
                             on_delete=models.SET_NULL, related_name="activity_logs")
    action = models.CharField(max_length=120)
    entity_type = models.CharField(max_length=80, blank=True)
    entity_id = models.CharField(max_length=80, blank=True)
    metadata = models.JSONField(default=dict, blank=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)

    class Meta(BaseModel.Meta):
        indexes = [models.Index(fields=["user", "created_at"])]


class Plan(BaseModel):
    """Offre tarifaire (page Pricing)."""
    name = models.CharField(max_length=80)
    slug = models.SlugField(max_length=90, unique=True)
    price_monthly = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    features = models.JSONField(default=list, blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class Subscription(BaseModel):
    STATUS = [("active", "Actif"), ("canceled", "Annulé"), ("trial", "Essai")]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="subscriptions")
    plan = models.ForeignKey(Plan, on_delete=models.PROTECT, related_name="subscriptions")
    status = models.CharField(max_length=12, choices=STATUS, default="trial")
    started_at = models.DateTimeField(auto_now_add=True)
    ends_at = models.DateTimeField(null=True, blank=True)


class Testimonial(BaseModel):
    """Témoignage de démonstration (clairement identifié comme fictif)."""
    author_name = models.CharField(max_length=100)
    role = models.CharField(max_length=100, blank=True)
    content = models.TextField()
    avatar = models.ImageField(upload_to="testimonials/", null=True, blank=True)
    is_published = models.BooleanField(default=True)
    is_demo = models.BooleanField(default=True)


class ContactMessage(BaseModel):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=160, blank=True)
    message = models.TextField()
    is_handled = models.BooleanField(default=False)
