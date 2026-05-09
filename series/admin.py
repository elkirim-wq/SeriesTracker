from django.contrib import admin
from .models import Serie, Genre, Plateforme, Progression


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ['nom']
    search_fields = ['nom']


@admin.register(Plateforme)
class PlateformeAdmin(admin.ModelAdmin):
    list_display = ['nom']
    search_fields = ['nom']


@admin.register(Serie)
class SerieAdmin(admin.ModelAdmin):
    list_display = ['titre', 'nb_saisons', 'nb_episodes', 'annee']
    list_filter = ['genres', 'plateformes']
    search_fields = ['titre', 'titre_original']
    filter_horizontal = ['genres', 'plateformes']


@admin.register(Progression)
class ProgressionAdmin(admin.ModelAdmin):
    list_display = ['user', 'serie', 'statut', 'note', 'saison_en_cours', 'episode_en_cours']
    list_filter = ['statut']
    search_fields = ['user__username', 'serie__titre']
    list_editable = ['note', 'statut']
