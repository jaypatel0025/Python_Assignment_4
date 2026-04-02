"""
Lab 11: Django Database Connectivity (MySQL or SQLite)
Set up database connectivity for a Django project.
"""

# SQLite (default - no extra setup needed)
SQLITE_SETTINGS = {
    'DATABASES': {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': 'BASE_DIR / db.sqlite3',
        }
    }
}

# MySQL Configuration (in settings.py)
MYSQL_SETTINGS = {
    'DATABASES': {
        'default': {
            'ENGINE': 'django.db.backends.mysql',
            'NAME': 'doctorfinder_db',
            'USER': 'root',
            'PASSWORD': 'your_password',
            'HOST': 'localhost',
            'PORT': '3306',
        }
    }
}

# Install MySQL connector:
# pip install mysqlclient

# doctor/models.py
from django.db import models

class Doctor(models.Model):
    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    experience = models.IntegerField()

    def __str__(self):
        return self.name

# Terminal commands:
# python manage.py makemigrations doctor
# python manage.py migrate
# python manage.py shell
# >>> from doctor.models import Doctor
# >>> Doctor.objects.create(name="Dr. Sharma", specialization="ENT", experience=5)
# >>> Doctor.objects.all()
