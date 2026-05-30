from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import RejestracjaForm


def login_view(request):
    if request.user.is_authenticated:
        return redirect('/offer-mng/')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            next_url = request.GET.get('next', '/offer-mng/')
            return redirect(next_url)
        messages.error(request, 'Nieprawidłowa nazwa użytkownika lub hasło.')
    return render(request, 'accounts/login.html')


def logout_view(request):
    logout(request)
    return redirect('/offer/')


def register_view(request):
    if request.method == 'POST':
        form = RejestracjaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Rejestracja przebiegła pomyślnie! Wkrótce skontaktujemy się z Tobą.')
            return redirect('/register')
    else:
        form = RejestracjaForm()
    return render(request, 'accounts/register.html', {'form': form})
