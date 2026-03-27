from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import AuthenticationForm
from .forms import PatientRegistrationForm, AdminRegistrationForm
from django.contrib.auth.decorators import login_required
from user_panel.models import CaregiverSettings

def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard_redirect')
        
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('dashboard_redirect')
    else:
        form = AuthenticationForm()
    return render(request, 'accounts/login.html', {'form': form})

def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard_redirect')

    if request.method == 'POST':
        form = PatientRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_patient = True
            user.save()
            CaregiverSettings.objects.create(user=user)
            login(request, user)
            return redirect('dashboard_redirect')
    else:
        form = PatientRegistrationForm()
    return render(request, 'accounts/register.html', {'form': form})

def logout_user(request):
    logout(request)
    return redirect('login')

def admin_login_view(request):
    # This view is kept for backward compatibility but users can also 
    # login via the main login page
    return redirect('login')

def admin_register_view(request):
    # Disabling admin registration as requested by user
    return redirect('login')
@login_required
def dashboard_redirect(request):
    if request.user.is_authenticated:
        if request.user.is_staff or request.user.is_superuser:
            return redirect('admin_dashboard')
        return redirect('user_dashboard')
    return redirect('login')
