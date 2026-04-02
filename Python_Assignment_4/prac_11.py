"""
Practical 11: Django Database Connectivity - Manage Doctor Records
Connect to SQLite/MySQL and perform basic operations.
"""

# ---- settings.py - SQLite (default) ----
SQLITE_CONFIG = {
    'DATABASES': {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': 'BASE_DIR / db.sqlite3',
        }
    }
}

# ---- settings.py - MySQL ----
MYSQL_CONFIG = {
    'DATABASES': {
        'default': {
            'ENGINE': 'django.db.backends.mysql',
            'NAME': 'doctorfinder_db',
            'USER': 'root',
            'PASSWORD': 'yourpassword',
            'HOST': 'localhost',
            'PORT': '3306',
        }
    }
}

# ---- doctor/models.py ----
from django.db import models

class Doctor(models.Model):
    name           = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    experience     = models.IntegerField(default=0)
    phone          = models.CharField(max_length=15)
    location       = models.CharField(max_length=200)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'doctors'

# ---- doctor/views.py ----
from django.shortcuts import render
# from .models import Doctor

def doctor_list(request):
    doctors = []  # Replace with: Doctor.objects.all()
    return render(request, 'doctor/list.html', {'doctors': doctors})

# ---- Shell Commands to test DB connection ----
SHELL_COMMANDS = """
python manage.py makemigrations
python manage.py migrate
python manage.py shell

>>> from doctor.models import Doctor
>>> Doctor.objects.create(name='Dr. Sharma', specialization='ENT', experience=5, phone='9876543210', location='Ahmedabad')
>>> Doctor.objects.all()
>>> Doctor.objects.filter(specialization='ENT')
>>> Doctor.objects.count()
"""
print(SHELL_COMMANDS)
