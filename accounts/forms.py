from django import forms
from .models import Rejestracja


class RejestracjaForm(forms.ModelForm):
    class Meta:
        model = Rejestracja
        fields = ['szkolenie', 'imie', 'nazwisko', 'telefon', 'email', 'zgoda_rodo']
        widgets = {
            'szkolenie': forms.Select(attrs={'class': 'form-select'}),
            'imie': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Imię'}),
            'nazwisko': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nazwisko'}),
            'telefon': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+48 000 000 000'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'adres@email.pl'}),
            'zgoda_rodo': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
