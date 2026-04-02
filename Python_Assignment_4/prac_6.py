"""
Practical 6: Create Django Project and 'doctor' App
"""

# ---- Terminal Commands ----
COMMANDS = """
django-admin startproject doctorfinder
cd doctorfinder
python manage.py startapp doctor
"""

# ---- settings.py: Add 'doctor' to INSTALLED_APPS ----
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'doctor',   # ← ADD THIS
]

# ---- doctor/models.py ----
from django.db import models

class Doctor(models.Model):
    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    experience = models.IntegerField(default=0)
    phone = models.CharField(max_length=15, blank=True)
    location = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return f"Dr. {self.name} ({self.specialization})"

# ---- doctor/views.py ----
from django.shortcuts import render
# from .models import Doctor

def home(request):
    return render(request, 'doctor/home.html', {'title': 'Doctor Finder'})

# ---- doctor/urls.py (create this file) ----
from django.urls import path
# from . import views
urlpatterns = [
    # path('', views.home, name='home'),
]

# ---- doctorfinder/urls.py ----
from django.contrib import admin
from django.urls import path, include
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('doctor.urls')),
]

# ---- Run migrations ----
# python manage.py makemigrations
# python manage.py migrate
# python manage.py runserver
