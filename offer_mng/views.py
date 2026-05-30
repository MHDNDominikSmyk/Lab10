from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Kategoria, Szkolenie
from .forms import KategoriaForm, SzkolenieForm


@login_required
def index(request):
    return render(request, 'offer_mng/index.html')


@login_required
def categ_list(request):
    kategorie = Kategoria.objects.all().order_by('kolejnosc', 'nazwa')
    return render(request, 'offer_mng/categ_list.html', {'kategorie': kategorie})


@login_required
def course_list(request):
    szkolenia = Szkolenie.objects.select_related('kategoria').order_by('kolejnosc', 'tytul')
    return render(request, 'offer_mng/course_list.html', {'szkolenia': szkolenia})


@login_required
def categ_add(request):
    if request.method == 'POST':
        form = KategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Kategoria została dodana.')
            return redirect('offer_mng:categ_list')
    else:
        form = KategoriaForm()
    return render(request, 'offer_mng/categ_add.html', {'form': form})


@login_required
def course_add(request):
    if request.method == 'POST':
        form = SzkolenieForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Szkolenie zostało dodane.')
            return redirect('offer_mng:course_list')
    else:
        form = SzkolenieForm()
    return render(request, 'offer_mng/course_add.html', {'form': form})
