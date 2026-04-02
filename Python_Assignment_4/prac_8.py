"""
Practical 8: Django Admin Panel - Custom Fields for Doctor Management
"""

# ---- doctor/models.py ----
from django.db import models

class Specialization(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

class Doctor(models.Model):
    GENDER_CHOICES = [('M', 'Male'), ('F', 'Female'), ('O', 'Other')]

    name = models.CharField(max_length=100)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    specialization = models.ForeignKey(Specialization, on_delete=models.CASCADE)
    experience = models.IntegerField(help_text="Years of experience")
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    location = models.CharField(max_length=200)
    bio = models.TextField(blank=True)
    available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Dr. {self.name}"

    class Meta:
        ordering = ['name']

# ---- doctor/admin.py ----
from django.contrib import admin
# from .models import Doctor, Specialization

class DoctorAdmin(admin.ModelAdmin):
    list_display  = ('name', 'specialization', 'experience', 'location', 'available')
    list_filter   = ('specialization', 'gender', 'available')
    search_fields = ('name', 'email', 'location')
    ordering      = ('name',)
    list_per_page = 20

    fieldsets = (
        ('Personal Information', {
            'fields': ('name', 'gender', 'phone', 'email')
        }),
        ('Professional Details', {
            'fields': ('specialization', 'experience', 'location', 'bio', 'available')
        }),
    )

# admin.site.register(Doctor, DoctorAdmin)
# admin.site.register(Specialization)
admin.site.site_header = "Doctor Finder Administration"
admin.site.site_title  = "Doctor Finder Admin"
admin.site.index_title = "Welcome to Doctor Finder Admin"

# Run:
# python manage.py makemigrations && python manage.py migrate
# python manage.py createsuperuser
# python manage.py runserver
# Visit: http://127.0.0.1:8000/admin/
