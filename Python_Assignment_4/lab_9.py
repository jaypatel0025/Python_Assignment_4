"""
Lab 9: URL Patterns and Template Integration
Create URL patterns with corresponding views and templates.
"""

# doctor/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('profile/', views.profile, name='profile'),
    path('contact/', views.contact, name='contact'),
]

# doctorfinder/urls.py
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('doctor.urls')),
]

# doctor/views.py
from django.shortcuts import render

def home(request):
    return render(request, 'doctor/home.html')

def profile(request):
    return render(request, 'doctor/profile.html')

def contact(request):
    return render(request, 'doctor/contact.html')

# templates/doctor/home.html
HOME_TEMPLATE = """
<!DOCTYPE html>
<html>
<head><title>Home - Doctor Finder</title></head>
<body>
    <nav>
        <a href="/">Home</a> |
        <a href="/profile/">Profile</a> |
        <a href="/contact/">Contact</a>
    </nav>
    <h1>Welcome to Doctor Finder</h1>
</body>
</html>
"""
