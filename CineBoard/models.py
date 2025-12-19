from django.db import models
from django.conf import settings

class TagView(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class FilmView(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    genre = models.CharField(max_length=150)
    release_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    rating = models.FloatField(default=0)
    tags = models.ManyToManyField(TagView, blank=True, related_name='films')
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='films'
    )

    def __str__(self):
        return self.title
