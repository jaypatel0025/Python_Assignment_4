"""
Lab 8: Django Admin Panel
Set up and customize the Django admin panel.
"""

# doctor/models.py
from django.db import models

class Doctor(models.Model):
    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    experience = models.IntegerField()
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    available = models.BooleanField(default=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Doctor"
        verbose_name_plural = "Doctors"

# doctor/admin.py
from django.contrib import admin
from .models import Doctor

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('name', 'specialization', 'experience', 'phone', 'available')
    list_filter = ('specialization', 'available')
    search_fields = ('name', 'specialization')
    ordering = ('name',)

# Terminal commands:
# python manage.py makemigrations
# python manage.py migrate
# python manage.py createsuperuser
# python manage.py runserver
# Visit: http://127.0.0.1:8000/admin/
