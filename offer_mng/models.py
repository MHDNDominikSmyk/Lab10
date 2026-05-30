from django.db import models


class Kategoria(models.Model):
    publikuj = models.BooleanField(default=True, verbose_name='Publikuj')
    kolejnosc = models.IntegerField(default=0, verbose_name='Kolejność')
    kategoria_nadrzedna = models.ForeignKey(
        'self', null=True, blank=True, on_delete=models.SET_NULL,
        verbose_name='Kategoria nadrzędna', related_name='podkategorie'
    )
    nazwa = models.CharField(max_length=200, verbose_name='Nazwa')

    class Meta:
        verbose_name = 'Kategoria'
        verbose_name_plural = 'Kategorie'
        ordering = ['kolejnosc', 'nazwa']

    def __str__(self):
        return self.nazwa


class Szkolenie(models.Model):
    kategoria = models.ForeignKey(Kategoria, on_delete=models.CASCADE, verbose_name='Kategoria')
    publikuj = models.BooleanField(default=True, verbose_name='Publikuj')
    kolejnosc = models.IntegerField(default=0, verbose_name='Kolejność')
    liczba_godzin = models.IntegerField(verbose_name='Liczba godzin')
    numer = models.CharField(max_length=50, verbose_name='Numer')
    cena = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Cena')
    tytul = models.CharField(max_length=200, verbose_name='Tytuł')
    opis = models.TextField(verbose_name='Opis')

    class Meta:
        verbose_name = 'Szkolenie'
        verbose_name_plural = 'Szkolenia'
        ordering = ['kolejnosc', 'tytul']

    def __str__(self):
        return f'{self.numer} - {self.tytul}'


class MessageTemplate(models.Model):
    nazwa = models.CharField(max_length=100, verbose_name='Nazwa')
    tresc = models.TextField(verbose_name='Treść')

    class Meta:
        verbose_name = 'Szablon wiadomości'
        verbose_name_plural = 'Szablony wiadomości'

    def __str__(self):
        return self.nazwa
