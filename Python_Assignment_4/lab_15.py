"""
Lab 15: Customizing the Django Admin Panel
Customize admin panel for detailed doctor record management.
"""

# doctor/models.py
from django.db import models

class Specialty(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Doctor(models.Model):
    AVAILABILITY_CHOICES = [
        ('MON', 'Monday'),
        ('TUE', 'Tuesday'),
        ('WED', 'Wednesday'),
        ('THU', 'Thursday'),
        ('FRI', 'Friday'),
        ('SAT', 'Saturday'),
    ]
    name = models.CharField(max_length=100)
    specialization = models.ForeignKey(Specialty, on_delete=models.SET_NULL, null=True)
    experience = models.IntegerField()
    availability = models.CharField(max_length=3, choices=AVAILABILITY_CHOICES)
    bio = models.TextField(blank=True)
    photo = models.ImageField(upload_to='doctors/', blank=True)

    def __str__(self):
        return self.name

# doctor/admin.py
from django.contrib import admin
from .models import Doctor, Specialty

class DoctorAdmin(admin.ModelAdmin):
    list_display = ('name', 'specialization', 'experience', 'availability')
    list_filter = ('specialization', 'availability')
    search_fields = ('name', 'bio')
    ordering = ('-experience',)
    readonly_fields = ('name',)

    fieldsets = (
        ('Personal Info', {
            'fields': ('name', 'photo', 'bio')
        }),
        ('Professional Info', {
            'fields': ('specialization', 'experience', 'availability')
        }),
    )

admin.site.register(Doctor, DoctorAdmin)
admin.site.register(Specialty)
admin.site.site_header = "Doctor Finder Admin"
admin.site.site_title = "Doctor Finder"
