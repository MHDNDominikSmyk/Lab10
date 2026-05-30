from django import forms
from .models import Kategoria, Szkolenie


class KategoriaForm(forms.ModelForm):
    class Meta:
        model = Kategoria
        fields = ['publikuj', 'kolejnosc', 'kategoria_nadrzedna', 'nazwa']
        widgets = {
            'nazwa': forms.TextInput(attrs={'class': 'form-control'}),
            'kolejnosc': forms.NumberInput(attrs={'class': 'form-control'}),
            'kategoria_nadrzedna': forms.Select(attrs={'class': 'form-select'}),
            'publikuj': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class SzkolenieForm(forms.ModelForm):
    class Meta:
        model = Szkolenie
        fields = ['kategoria', 'publikuj', 'kolejnosc', 'liczba_godzin', 'numer', 'cena', 'tytul', 'opis']
        widgets = {
            'kategoria': forms.Select(attrs={'class': 'form-select'}),
            'tytul': forms.TextInput(attrs={'class': 'form-control'}),
            'numer': forms.TextInput(attrs={'class': 'form-control'}),
            'opis': forms.Textarea(attrs={'class': 'form-control', 'rows': 5}),
            'cena': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'liczba_godzin': forms.NumberInput(attrs={'class': 'form-control'}),
            'kolejnosc': forms.NumberInput(attrs={'class': 'form-control'}),
            'publikuj': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
