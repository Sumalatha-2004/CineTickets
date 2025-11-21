from django.contrib import admin
from .models import Movie, Cast

# Register your models here.
@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ('title', 'release_date', 'genre', 'language', 'status','created_at', 'movie_image','synopsis')

    
@admin.register(Cast)
class CastAdmin(admin.ModelAdmin):
    list_display = ('movie', 'name', 'role', 'image')