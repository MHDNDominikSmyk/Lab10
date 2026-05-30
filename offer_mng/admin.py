from django.contrib import admin
from .models import Kategoria, Szkolenie, MessageTemplate


@admin.register(Kategoria)
class KategoriaAdmin(admin.ModelAdmin):
    list_display = ['nazwa', 'kolejnosc', 'publikuj', 'kategoria_nadrzedna']
    list_filter = ['publikuj', 'kategoria_nadrzedna']
    search_fields = ['nazwa']
    ordering = ['kolejnosc', 'nazwa']
    list_editable = ['publikuj', 'kolejnosc']


@admin.register(Szkolenie)
class SzkolenieAdmin(admin.ModelAdmin):
    list_display = ['numer', 'tytul', 'kategoria', 'cena', 'liczba_godzin', 'kolejnosc', 'publikuj']
    list_filter = ['publikuj', 'kategoria']
    search_fields = ['tytul', 'numer', 'opis']
    ordering = ['kolejnosc', 'tytul']
    list_editable = ['publikuj', 'kolejnosc']


@admin.register(MessageTemplate)
class MessageTemplateAdmin(admin.ModelAdmin):
    list_display = ['nazwa']
    search_fields = ['nazwa', 'tresc']
