from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator


class Genre(models.Model):
    nom = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.nom

    class Meta:
        verbose_name = "Genre"
        ordering = ['nom']


class Plateforme(models.Model):
    nom = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.nom

    class Meta:
        verbose_name = "Plateforme"
        ordering = ['nom']


class Serie(models.Model):
    titre = models.CharField(max_length=200)
    titre_original = models.CharField(max_length=200, blank=True)
    nb_saisons = models.PositiveIntegerField(default=1)
    nb_episodes = models.PositiveIntegerField(default=1)
    genres = models.ManyToManyField(Genre, blank=True)
    plateformes = models.ManyToManyField(Plateforme, blank=True)
    description = models.TextField(blank=True)
    annee = models.PositiveIntegerField(null=True, blank=True)
    image_url = models.URLField(blank=True, help_text="URL de l'affiche (ex: TMDB)")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titre

    class Meta:
        verbose_name = "Série"
        ordering = ['titre']


class Progression(models.Model):
    STATUT_CHOICES = [
        ('en_cours', 'En cours'),
        ('termine', 'Terminé'),
        ('pause', 'En pause'),
        ('abandonne', 'Abandonné'),
        ('a_voir', 'À voir'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='progressions')
    serie = models.ForeignKey(Serie, on_delete=models.CASCADE, related_name='progressions')
    saison_en_cours = models.PositiveIntegerField(default=1)
    episode_en_cours = models.PositiveIntegerField(default=1)
    note = models.FloatField(
        null=True, blank=True,
        validators=[MinValueValidator(0), MaxValueValidator(10)]
    )
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='a_voir')
    commentaire = models.TextField(blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('user', 'serie')
        verbose_name = "Progression"

    def __str__(self):
        return f"{self.user.username} — {self.serie.titre}"

    def pourcentage(self):
        if self.serie.nb_episodes == 0:
            return 0
        eps_vus = (self.saison_en_cours - 1) * (self.serie.nb_episodes // max(self.serie.nb_saisons, 1)) + self.episode_en_cours
        return min(int(eps_vus / self.serie.nb_episodes * 100), 100)

    def etoiles(self):
        if self.note is None:
            return []
        full = int(self.note / 2)
        half = 1 if (self.note / 2 - full) >= 0.5 else 0
        empty = 5 - full - half
        return ['full'] * full + ['half'] * half + ['empty'] * empty
