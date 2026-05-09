from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib import messages
from django.db.models import Q, Avg
from .models import Serie, Progression, Genre, Plateforme
from .forms import SerieForm, ProgressionForm, RechercheForm


def landing(request):
    """Page d'accueil publique — visible sans connexion."""
    series_une = Serie.objects.all().order_by('-created_at')[:8]
    q = request.GET.get('q', '').strip()
    resultats = None
    if q:
        resultats = Serie.objects.filter(
            Q(titre__icontains=q) | Q(titre_original__icontains=q)
        )
    return render(request, 'series/landing.html', {
        'series_une': series_une,
        'q': q,
        'resultats': resultats,
        'nb_series': Serie.objects.count(),
        'nb_genres': Genre.objects.count(),
    })


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'series/login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('login')


def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'series/register.html', {'form': form})


@login_required
def home(request):
    form = RechercheForm(request.GET)
    progressions = Progression.objects.filter(user=request.user).select_related('serie')

    if form.is_valid():
        q = form.cleaned_data.get('q')
        note_min = form.cleaned_data.get('note_min')
        statut = form.cleaned_data.get('statut')
        genre = form.cleaned_data.get('genre')

        if q:
            progressions = progressions.filter(
                Q(serie__titre__icontains=q) | Q(serie__titre_original__icontains=q)
            )
        if note_min is not None:
            progressions = progressions.filter(note__gte=note_min)
        if statut:
            progressions = progressions.filter(statut=statut)
        if genre:
            progressions = progressions.filter(serie__genres=genre)

    stats = {
        'total': progressions.count(),
        'terminees': progressions.filter(statut='termine').count(),
        'en_cours': progressions.filter(statut='en_cours').count(),
        'note_moy': progressions.filter(note__isnull=False).aggregate(Avg('note'))['note__avg'],
    }

    return render(request, 'series/home.html', {
        'progressions': progressions,
        'form': form,
        'stats': stats,
    })


@login_required
def serie_list(request):
    series = Serie.objects.all()
    q = request.GET.get('q', '')
    genre_id = request.GET.get('genre', '')
    plateforme_id = request.GET.get('plateforme', '')

    if q:
        series = series.filter(Q(titre__icontains=q) | Q(titre_original__icontains=q))
    if genre_id:
        series = series.filter(genres__id=genre_id)
    if plateforme_id:
        series = series.filter(plateformes__id=plateforme_id)

    user_series_ids = Progression.objects.filter(user=request.user).values_list('serie_id', flat=True)

    return render(request, 'series/serie_list.html', {
        'series': series,
        'genres': Genre.objects.all(),
        'plateformes': Plateforme.objects.all(),
        'user_series_ids': list(user_series_ids),
        'q': q,
    })


@login_required
def serie_detail(request, pk):
    serie = get_object_or_404(Serie, pk=pk)
    progression = Progression.objects.filter(user=request.user, serie=serie).first()
    return render(request, 'series/serie_detail.html', {'serie': serie, 'progression': progression})


@login_required
def serie_add(request):
    if request.method == 'POST':
        form = SerieForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Série ajoutée avec succès !')
            return redirect('serie_list')
    else:
        form = SerieForm()
    return render(request, 'series/serie_form.html', {'form': form, 'titre': 'Ajouter une série'})


@login_required
def serie_edit(request, pk):
    serie = get_object_or_404(Serie, pk=pk)
    if request.method == 'POST':
        form = SerieForm(request.POST, instance=serie)
        if form.is_valid():
            form.save()
            messages.success(request, 'Série modifiée avec succès !')
            return redirect('serie_detail', pk=pk)
    else:
        form = SerieForm(instance=serie)
    return render(request, 'series/serie_form.html', {'form': form, 'titre': 'Modifier la série'})


@login_required
def serie_delete(request, pk):
    serie = get_object_or_404(Serie, pk=pk)
    if request.method == 'POST':
        serie.delete()
        messages.success(request, 'Série supprimée.')
        return redirect('serie_list')
    return render(request, 'series/serie_confirm_delete.html', {'serie': serie})


@login_required
def progression_add(request, serie_pk):
    serie = get_object_or_404(Serie, pk=serie_pk)
    if Progression.objects.filter(user=request.user, serie=serie).exists():
        messages.warning(request, 'Vous suivez déjà cette série.')
        return redirect('home')
    if request.method == 'POST':
        form = ProgressionForm(request.POST)
        if form.is_valid():
            p = form.save(commit=False)
            p.user = request.user
            p.serie = serie
            p.save()
            messages.success(request, f'"{serie.titre}" ajoutée à votre liste !')
            return redirect('home')
    else:
        form = ProgressionForm()
    return render(request, 'series/progression_form.html', {'form': form, 'serie': serie})


@login_required
def progression_edit(request, pk):
    progression = get_object_or_404(Progression, pk=pk, user=request.user)
    if request.method == 'POST':
        form = ProgressionForm(request.POST, instance=progression)
        if form.is_valid():
            form.save()
            messages.success(request, 'Progression mise à jour !')
            return redirect('home')
    else:
        form = ProgressionForm(instance=progression)
    return render(request, 'series/progression_form.html', {'form': form, 'serie': progression.serie})


@login_required
def progression_delete(request, pk):
    progression = get_object_or_404(Progression, pk=pk, user=request.user)
    if request.method == 'POST':
        titre = progression.serie.titre
        progression.delete()
        messages.success(request, f'"{titre}" retirée de votre liste.')
    return redirect('home')
