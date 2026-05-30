from django.contrib import admin
from .models import Rejestracja


@admin.register(Rejestracja)
class RejestracjaAdmin(admin.ModelAdmin):
    list_display = ['imie', 'nazwisko', 'email', 'telefon', 'szkolenie', 'status', 'zgoda_rodo', 'data_rejestracji']
    list_filter = ['status', 'zgoda_rodo', 'szkolenie']
    search_fields = ['imie', 'nazwisko', 'email', 'telefon']
    ordering = ['-data_rejestracji']
    readonly_fields = ['data_rejestracji']
    list_editable = ['status']
