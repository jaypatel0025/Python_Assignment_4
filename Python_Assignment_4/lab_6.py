"""
Lab 6: Project and App Creation
Create a Django project with an app to manage doctor profiles.
"""

# Terminal commands:
COMMANDS = """
# Create project
django-admin startproject doctorfinder
cd doctorfinder

# Create app named 'doctor'
python manage.py startapp doctor
"""

# After creating app, register it in settings.py:
# INSTALLED_APPS = [
#     ...
#     'doctor',
# ]

# doctor/models.py
from django.db import models

class Doctor(models.Model):
    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    experience = models.IntegerField()
    location = models.CharField(max_length=200)

    def __str__(self):
        return self.name

# doctor/views.py
from django.shortcuts import render
from .models import Doctor

def doctor_list(request):
    doctors = Doctor.objects.all()
    return render(request, 'doctor/doctor_list.html', {'doctors': doctors})

# doctor/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.doctor_list, name='doctor_list'),
]

# doctorfinder/urls.py
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('doctors/', include('doctor.urls')),
]
