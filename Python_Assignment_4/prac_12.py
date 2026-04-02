"""
Practical 12: CRUD Operations on Doctor Profiles using Django ORM
"""

# ---- doctor/models.py ----
from django.db import models

class Doctor(models.Model):
    name           = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    experience     = models.IntegerField()
    location       = models.CharField(max_length=200)
    available      = models.BooleanField(default=True)

    def __str__(self):
        return self.name

# ---- doctor/views.py - Full CRUD ----
from django.shortcuts import render, redirect, get_object_or_404
# from .models import Doctor
# from .forms import DoctorForm

def doctor_list(request):
    doctors = []  # Doctor.objects.all()
    return render(request, 'doctor/list.html', {'doctors': doctors})

def doctor_create(request):
    if request.method == 'POST':
        # form = DoctorForm(request.POST)
        # if form.is_valid():
        #     form.save()
        return redirect('doctor_list')
    # form = DoctorForm()
    return render(request, 'doctor/form.html')

def doctor_update(request, pk):
    doctor = None  # get_object_or_404(Doctor, pk=pk)
    if request.method == 'POST':
        # form = DoctorForm(request.POST, instance=doctor)
        # if form.is_valid(): form.save()
        return redirect('doctor_list')
    return render(request, 'doctor/form.html')

def doctor_delete(request, pk):
    doctor = None  # get_object_or_404(Doctor, pk=pk)
    if request.method == 'POST':
        # doctor.delete()
        return redirect('doctor_list')
    return render(request, 'doctor/confirm_delete.html', {'doctor': doctor})

# ---- doctor/forms.py ----
from django import forms
# from .models import Doctor

class DoctorForm(forms.ModelForm):
    class Meta:
        # model = Doctor
        fields = ['name', 'specialization', 'experience', 'location', 'available']
        widgets = {
            'name':           forms.TextInput(attrs={'class': 'form-control'}),
            'specialization': forms.TextInput(attrs={'class': 'form-control'}),
            'experience':     forms.NumberInput(attrs={'class': 'form-control'}),
            'location':       forms.TextInput(attrs={'class': 'form-control'}),
        }

# ---- doctor/urls.py ----
from django.urls import path
# from . import views

urlpatterns_example = [
    # path('',                    views.doctor_list,   name='doctor_list'),
    # path('create/',             views.doctor_create, name='doctor_create'),
    # path('update/<int:pk>/',    views.doctor_update, name='doctor_update'),
    # path('delete/<int:pk>/',    views.doctor_delete, name='doctor_delete'),
]
