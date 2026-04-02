"""
Practical 15: Customized Admin Panel - Detailed Doctor Info
(Specialties, Availability, Photos)
"""

# ---- doctor/models.py ----
from django.db import models

class Specialty(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = "Specialties"

class Doctor(models.Model):
    DAY_CHOICES = [
        ('MON', 'Monday'), ('TUE', 'Tuesday'), ('WED', 'Wednesday'),
        ('THU', 'Thursday'), ('FRI', 'Friday'), ('SAT', 'Saturday'), ('SUN', 'Sunday'),
    ]
    name          = models.CharField(max_length=100)
    specialty     = models.ForeignKey(Specialty, on_delete=models.SET_NULL, null=True)
    experience    = models.IntegerField()
    phone         = models.CharField(max_length=15)
    email         = models.EmailField(unique=True)
    location      = models.CharField(max_length=200)
    bio           = models.TextField(blank=True)
    photo         = models.ImageField(upload_to='doctors/', blank=True)
    availability  = models.CharField(max_length=3, choices=DAY_CHOICES, default='MON')
    consultation_fee = models.DecimalField(max_digits=8, decimal_places=2, default=500)
    rating        = models.FloatField(default=0.0)
    is_active     = models.BooleanField(default=True)

    def __str__(self):
        return f"Dr. {self.name}"

# ---- doctor/admin.py ----
from django.contrib import admin
from django.utils.html import format_html
# from .models import Doctor, Specialty

class DoctorAdmin(admin.ModelAdmin):
    list_display  = ('photo_preview', 'name', 'specialty', 'experience',
                     'consultation_fee', 'availability', 'rating', 'is_active')
    list_filter   = ('specialty', 'availability', 'is_active')
    search_fields = ('name', 'email', 'location')
    ordering      = ('-rating',)
    list_per_page = 15
    list_editable = ('is_active',)

    def photo_preview(self, obj):
        if obj.photo:
            return format_html('<img src="{}" width="40" height="40" style="border-radius:50%"/>',
                               obj.photo.url)
        return "No Photo"
    photo_preview.short_description = 'Photo'

    fieldsets = (
        ('Personal', {
            'fields': ('name', 'photo', 'phone', 'email')
        }),
        ('Professional', {
            'fields': ('specialty', 'experience', 'bio', 'location',
                       'consultation_fee', 'availability', 'rating', 'is_active')
        }),
    )

# admin.site.register(Doctor, DoctorAdmin)
# admin.site.register(Specialty)
admin.site.site_header  = "Doctor Finder Admin"
admin.site.site_title   = "Doctor Finder"
admin.site.index_title  = "Dashboard"
