from django.contrib import admin
from .models import FilmView, TagView

@admin.register(TagView)
class TagAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)

@admin.register(FilmView)
class FilmAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'genre', 'release_date', 'rating', 'author')
    list_filter = ('genre', 'tags')
    search_fields = ('title', 'genre')
    filter_horizontal = ('tags',)
