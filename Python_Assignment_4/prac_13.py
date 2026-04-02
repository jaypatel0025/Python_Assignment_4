"""
Practical 13: Django Forms and Authentication
User signup, login, logout, password reset, and profile update.
"""

# ---- doctor/forms.py ----
from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm, PasswordChangeForm
from django.contrib.auth.models import User

class SignUpForm(UserCreationForm):
    email      = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=50)
    last_name  = forms.CharField(max_length=50)

    class Meta:
        model = User
        fields = ('username', 'first_name', 'last_name', 'email', 'password1', 'password2')

class LoginForm(AuthenticationForm):
    pass

class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model  = User
        fields = ('first_name', 'last_name', 'email')

# ---- doctor/views.py ----
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib import messages
# from .forms import SignUpForm, LoginForm, ProfileUpdateForm

def signup(request):
    if request.method == 'POST':
        form = None  # SignUpForm(request.POST)
        # if form.is_valid():
        #     user = form.save()
        #     login(request, user)
        #     messages.success(request, 'Account created!')
        return redirect('home')
    # form = SignUpForm()
    return render(request, 'doctor/signup.html')

def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('home')
        messages.error(request, 'Invalid credentials')
    return render(request, 'doctor/login.html')

def user_logout(request):
    logout(request)
    return redirect('login')

@login_required
def profile(request):
    if request.method == 'POST':
        # form = ProfileUpdateForm(request.POST, instance=request.user)
        # if form.is_valid(): form.save(); messages.success(request, 'Profile updated!')
        return redirect('profile')
    return render(request, 'doctor/profile.html')
