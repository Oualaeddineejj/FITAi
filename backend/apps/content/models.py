"""Mini-CMS : articles, conseils, FAQ, contenus éducatifs."""
from django.conf import settings
from django.db import models

from core.models import BaseModel


class Article(BaseModel):
    TYPES = [("article", "Article"), ("tip", "Conseil"), ("faq", "FAQ"), ("educational", "Éducatif")]
    STATUS = [("draft", "Brouillon"), ("published", "Publié"), ("archived", "Archivé")]
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, db_index=True)
    excerpt = models.CharField(max_length=300, blank=True)
    body = models.TextField(blank=True)
    category = models.ForeignKey("exercises.Category", null=True, blank=True,
                                 on_delete=models.SET_NULL, related_name="articles")
    cover_image = models.ImageField(upload_to="articles/", null=True, blank=True)
    type = models.CharField(max_length=15, choices=TYPES, default="article")
    status = models.CharField(max_length=12, choices=STATUS, default="draft", db_index=True)
    author = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True,
                               on_delete=models.SET_NULL, related_name="articles")
    published_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.title
