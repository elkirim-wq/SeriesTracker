"""
Script de données de démo pour SeriesTracker.
Lance avec : python populate_demo.py
"""
import os, django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'seriestracker.settings')
django.setup()

from django.contrib.auth.models import User
from series.models import Genre, Plateforme, Serie, Progression

# Genres
genres_data = ['Drame', 'Sci-Fi', 'Comédie', 'Thriller', 'Action', 'Horreur', 'Fantasy', 'Crime', 'Documentaire']
genres = {g: Genre.objects.get_or_create(nom=g)[0] for g in genres_data}

# Plateformes
plateformes_data = ['Netflix', 'Disney+', 'HBO Max', 'Amazon Prime', 'Apple TV+']
plateformes = {p: Plateforme.objects.get_or_create(nom=p)[0] for p in plateformes_data}

# Séries
series_data = [
    {
        'titre': 'Breaking Bad',
        'titre_original': 'Breaking Bad',
        'nb_saisons': 5, 'nb_episodes': 62, 'annee': 2008,
        'genres': ['Drame', 'Crime', 'Thriller'],
        'plateformes': ['Netflix'],
        'description': 'Un professeur de chimie atteint d\'un cancer se reconvertit en fabricant de méthamphétamine.'
    },
    {
        'titre': 'La Casa de Papel',
        'titre_original': 'Money Heist',
        'nb_saisons': 5, 'nb_episodes': 41, 'annee': 2017,
        'genres': ['Crime', 'Thriller', 'Action'],
        'plateformes': ['Netflix'],
        'description': 'Un groupe de cambrioleurs tente de réaliser le plus grand braquage de l\'histoire.'
    },
    {
        'titre': 'Stranger Things',
        'titre_original': 'Stranger Things',
        'nb_saisons': 4, 'nb_episodes': 34, 'annee': 2016,
        'genres': ['Sci-Fi', 'Horreur', 'Drame'],
        'plateformes': ['Netflix'],
        'description': 'Dans une ville américaine, des événements surnaturels surgissent après la disparition d\'un enfant.'
    },
    {
        'titre': 'Game of Thrones',
        'titre_original': 'Game of Thrones',
        'nb_saisons': 8, 'nb_episodes': 73, 'annee': 2011,
        'genres': ['Fantasy', 'Drame', 'Action'],
        'plateformes': ['HBO Max'],
        'description': 'Des familles nobles se disputent le Trône de Fer dans un monde médiéval fantastique.'
    },
    {
        'titre': 'The Mandalorian',
        'titre_original': 'The Mandalorian',
        'nb_saisons': 3, 'nb_episodes': 24, 'annee': 2019,
        'genres': ['Sci-Fi', 'Action'],
        'plateformes': ['Disney+'],
        'description': 'Un chasseur de primes solitaire parcourt la galaxie à la périphérie de l\'Empire.'
    },
    {
        'titre': 'Squid Game',
        'titre_original': '오징어 게임',
        'nb_saisons': 2, 'nb_episodes': 17, 'annee': 2021,
        'genres': ['Thriller', 'Drame'],
        'plateformes': ['Netflix'],
        'description': 'Des centaines de joueurs désespérés participent à des jeux d\'enfants mortels pour un jackpot colossal.'
    },
    {
        'titre': 'The Last of Us',
        'titre_original': 'The Last of Us',
        'nb_saisons': 2, 'nb_episodes': 17, 'annee': 2023,
        'genres': ['Sci-Fi', 'Drame', 'Horreur'],
        'plateformes': ['HBO Max'],
        'description': 'Dans un monde post-apocalyptique ravagé par une infection fongique, un homme escorte une adolescente immunisée.'
    },
    {
        'titre': 'Ted Lasso',
        'titre_original': 'Ted Lasso',
        'nb_saisons': 3, 'nb_episodes': 34, 'annee': 2020,
        'genres': ['Comédie', 'Drame'],
        'plateformes': ['Apple TV+'],
        'description': 'Un entraîneur américain de football américain est recruté pour entraîner une équipe de football anglais.'
    },
    {
        'titre': 'Narcos',
        'titre_original': 'Narcos',
        'nb_saisons': 3, 'nb_episodes': 30, 'annee': 2015,
        'genres': ['Crime', 'Drame', 'Thriller'],
        'plateformes': ['Netflix'],
        'description': 'La montée en puissance du baron de la drogue colombien Pablo Escobar.'
    },
    {
        'titre': 'The Boys',
        'titre_original': 'The Boys',
        'nb_saisons': 4, 'nb_episodes': 32, 'annee': 2019,
        'genres': ['Action', 'Sci-Fi', 'Comédie'],
        'plateformes': ['Amazon Prime'],
        'description': 'Un groupe de vigilantes combat des super-héros corrompus qui abusent de leurs pouvoirs.'
    },
]

for s in series_data:
    obj, _ = Serie.objects.get_or_create(
        titre=s['titre'],
        defaults={
            'titre_original': s.get('titre_original', ''),
            'nb_saisons': s['nb_saisons'],
            'nb_episodes': s['nb_episodes'],
            'annee': s.get('annee'),
            'description': s.get('description', ''),
        }
    )
    obj.genres.set([genres[g] for g in s.get('genres', [])])
    obj.plateformes.set([plateformes[p] for p in s.get('plateformes', [])])
    obj.save()

print(f"✅ {Serie.objects.count()} séries créées")
print(f"✅ {Genre.objects.count()} genres créés")
print(f"✅ {Plateforme.objects.count()} plateformes créées")

# Superuser admin
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@seriestracker.com', 'admin1234')
    print("✅ Superuser créé : admin / admin1234")

# Utilisateur démo
demo, created = User.objects.get_or_create(username='demo')
if created:
    demo.set_password('demo1234')
    demo.save()
    print("✅ Utilisateur démo créé : demo / demo1234")

# Quelques progressions pour l'utilisateur démo
progressions_demo = [
    ('Breaking Bad',    'termine',  9,  5, 62),
    ('Squid Game',      'termine',  9.5, 2, 17),
    ('Game of Thrones', 'abandonne',6,  5, 40),
    ('The Last of Us',  'en_cours', 8.5, 1, 6),
    ('Stranger Things', 'en_cours', 8,  4, 30),
    ('Narcos',          'a_voir',   None, 1, 1),
]

for titre, statut, note, saison, episode in progressions_demo:
    serie = Serie.objects.get(titre=titre)
    Progression.objects.get_or_create(
        user=demo, serie=serie,
        defaults={'statut': statut, 'note': note, 'saison_en_cours': saison, 'episode_en_cours': episode}
    )

print(f"✅ {Progression.objects.filter(user=demo).count()} progressions démo créées")
print("\n🎉 Base de données prête !")
print("   → Admin Django : http://127.0.0.1:8000/admin/  (admin / admin1234)")
print("   → Compte démo  : demo / demo1234")
