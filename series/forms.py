from django import forms
from .models import Serie, Progression, Genre, Plateforme


class SerieForm(forms.ModelForm):
    class Meta:
        model = Serie
        fields = ['titre', 'titre_original', 'nb_saisons', 'nb_episodes', 'genres', 'plateformes', 'description', 'annee', 'image_url']
        widgets = {
            'titre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Titre de la série'}),
            'titre_original': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Titre original (optionnel)'}),
            'nb_saisons': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'nb_episodes': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'genres': forms.CheckboxSelectMultiple(),
            'plateformes': forms.CheckboxSelectMultiple(),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'annee': forms.NumberInput(attrs={'class': 'form-control', 'min': 1900, 'max': 2100}),
            'image_url': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'https://image.tmdb.org/...'}),
        }


class ProgressionForm(forms.ModelForm):
    class Meta:
        model = Progression
        fields = ['saison_en_cours', 'episode_en_cours', 'note', 'statut', 'commentaire']
        widgets = {
            'saison_en_cours': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'episode_en_cours': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'note': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 10, 'step': 0.5}),
            'statut': forms.Select(attrs={'class': 'form-select'}),
            'commentaire': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }


class RechercheForm(forms.Form):
    q = forms.CharField(required=False, widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Rechercher une série...',
    }))
    note_min = forms.FloatField(required=False, min_value=0, max_value=10, widget=forms.NumberInput(attrs={
        'class': 'form-control', 'step': '0.5', 'placeholder': 'Note min'
    }))
    statut = forms.ChoiceField(required=False, choices=[('', 'Tous les statuts')] + Progression.STATUT_CHOICES,
                               widget=forms.Select(attrs={'class': 'form-select'}))
    genre = forms.ModelChoiceField(required=False, queryset=Genre.objects.all(),
                                   empty_label='Tous les genres',
                                   widget=forms.Select(attrs={'class': 'form-select'}))
