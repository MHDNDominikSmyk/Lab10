import json
import os
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse, HttpResponse
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
from offer_mng.models import Kategoria, Szkolenie, MessageTemplate
from accounts.models import Rejestracja


# --- Widoki publiczne ---

def categories(request):
    kategorie = Kategoria.objects.filter(publikuj=True).order_by('kolejnosc', 'nazwa')
    return render(request, 'offer_public/categories.html', {'kategorie': kategorie})


def courses(request, kateg_id):
    kategoria = get_object_or_404(Kategoria, pk=kateg_id, publikuj=True)
    szkolenia = Szkolenie.objects.filter(kategoria=kategoria, publikuj=True).order_by('kolejnosc')
    return render(request, 'offer_public/courses.html', {
        'kategoria': kategoria,
        'szkolenia': szkolenia,
    })


def course_detail(request, kateg_id, pk):
    kategoria = get_object_or_404(Kategoria, pk=kateg_id)
    szkolenie = get_object_or_404(Szkolenie, pk=pk, kategoria=kategoria)
    return render(request, 'offer_public/course_detail.html', {
        'szkolenie': szkolenie,
        'kategoria': kategoria,
    })


# --- API Endpoints ---

def api_form_templates(request):
    file_path = os.path.join(settings.BASE_DIR, 'data', 'formTemplates.json')
    with open(file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return JsonResponse(data, safe=False, json_dumps_params={'ensure_ascii': False})


def api_message_templates(request):
    templates = MessageTemplate.objects.all()
    html = '<!DOCTYPE html><html><body>'
    for t in templates:
        html += f'<h2>{t.nazwa}</h2><div>{t.tresc}</div><hr>'
    html += '</body></html>'
    return HttpResponse(html, content_type='text/html; charset=utf-8')


def api_categories(request):
    data = [
        {'id': 1, 'nazwa': 'Programowanie'},
        {'id': 2, 'nazwa': 'Zarządzanie projektami'},
        {'id': 3, 'nazwa': 'Design i UX'},
        {'id': 4, 'nazwa': 'Cyberbezpieczeństwo'},
    ]
    return JsonResponse(data, safe=False, json_dumps_params={'ensure_ascii': False})


def api_courses(request):
    szkolenia = Szkolenie.objects.select_related('kategoria').all()
    data = [
        {
            'id': s.id,
            'kategoria_id': s.kategoria_id,
            'kategoria_nazwa': s.kategoria.nazwa,
            'publikuj': s.publikuj,
            'kolejnosc': s.kolejnosc,
            'liczba_godzin': s.liczba_godzin,
            'numer': s.numer,
            'cena': str(s.cena),
            'tytul': s.tytul,
            'opis': s.opis,
        }
        for s in szkolenia
    ]
    return JsonResponse(data, safe=False, json_dumps_params={'ensure_ascii': False})


def api_registers(request):
    rejestracje = Rejestracja.objects.select_related('szkolenie').all()
    data = [
        {
            'id': r.id,
            'szkolenie_id': r.szkolenie_id,
            'szkolenie_tytul': r.szkolenie.tytul,
            'zgoda_rodo': r.zgoda_rodo,
            'status': r.status,
            'data_rejestracji': r.data_rejestracji.isoformat(),
            'imie': r.imie,
            'nazwisko': r.nazwisko,
            'telefon': r.telefon,
            'email': r.email,
        }
        for r in rejestracje
    ]
    return JsonResponse(data, safe=False, json_dumps_params={'ensure_ascii': False})


@csrf_exempt
def api_register(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            r = Rejestracja.objects.create(
                szkolenie_id=data['szkolenie_id'],
                zgoda_rodo=data.get('zgoda_rodo', False),
                status='oczekujacy',
                imie=data['imie'],
                nazwisko=data['nazwisko'],
                telefon=data['telefon'],
                email=data['email'],
            )
            return JsonResponse({'id': r.id, 'status': 'created'}, status=201)
        except (KeyError, ValueError) as e:
            return JsonResponse({'error': str(e)}, status=400)
    return JsonResponse({'error': 'Tylko metoda POST'}, status=405)


def api_register_detail(request, pk):
    r = get_object_or_404(Rejestracja, pk=pk)
    data = {
        'id': r.id,
        'szkolenie_id': r.szkolenie_id,
        'szkolenie_tytul': r.szkolenie.tytul,
        'zgoda_rodo': r.zgoda_rodo,
        'status': r.status,
        'data_rejestracji': r.data_rejestracji.isoformat(),
        'imie': r.imie,
        'nazwisko': r.nazwisko,
        'telefon': r.telefon,
        'email': r.email,
    }
    return JsonResponse(data, json_dumps_params={'ensure_ascii': False})
