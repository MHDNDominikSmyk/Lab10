from django.db import models
from offer_mng.models import Szkolenie

STATUS_CHOICES = [
    ('oczekujacy', 'Oczekujący'),
    ('potwierdzony', 'Potwierdzony'),
    ('anulowany', 'Anulowany'),
]


class Rejestracja(models.Model):
    szkolenie = models.ForeignKey(Szkolenie, on_delete=models.CASCADE, verbose_name='Szkolenie')
    zgoda_rodo = models.BooleanField(default=False, verbose_name='Zgoda RODO')
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='oczekujacy', verbose_name='Status')
    data_rejestracji = models.DateTimeField(auto_now_add=True, verbose_name='Data i godzina rejestracji')
    imie = models.CharField(max_length=100, verbose_name='Imię')
    nazwisko = models.CharField(max_length=100, verbose_name='Nazwisko')
    telefon = models.CharField(max_length=20, verbose_name='Telefon')
    email = models.EmailField(verbose_name='Email')

    class Meta:
        verbose_name = 'Rejestracja'
        verbose_name_plural = 'Rejestracje'
        ordering = ['-data_rejestracji']

    def __str__(self):
        return f'{self.imie} {self.nazwisko} – {self.szkolenie}'
