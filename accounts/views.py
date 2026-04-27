from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from .forms import RegisterForm, LoginForm
from django.views.decorators.http import require_POST


def auth_page(request):
    if request.user.is_authenticated:
        return redirect('/')

    login_form = LoginForm()
    register_form = RegisterForm()

    return render(request, 'accounts/auth.html', {
        'login_form': login_form,
        'register_form': register_form
    })

def register_view(request):
    if request.user.is_authenticated:
        return redirect('/')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('/')
        else:
            messages.error(request, "Registration failed")

    return redirect('auth_page')


def login_view(request):
    if request.user.is_authenticated:
        return redirect('/')

    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('/')
        else:
            messages.error(request, "Invalid credentials")

    return redirect('auth_page')


@require_POST
def logout_view(request):
    logout(request)
    return redirect('/')