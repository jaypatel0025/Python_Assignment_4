"""
Practical 7: MVT Architecture - Display Doctor Information
Models, Views, and Templates working together.
"""

# ---- doctor/models.py ----
from django.db import models

class Doctor(models.Model):
    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    experience = models.IntegerField()
    location = models.CharField(max_length=200)
    available = models.BooleanField(default=True)

    def __str__(self):
        return self.name

# ---- doctor/views.py ----
from django.shortcuts import render
# from .models import Doctor

def doctor_list(request):
    # In real project: doctors = Doctor.objects.filter(available=True)
    doctors = [
        {'name': 'Dr. Anjali Sharma', 'specialization': 'Cardiologist',  'experience': 10, 'location': 'Ahmedabad'},
        {'name': 'Dr. Rahul Shah',    'specialization': 'Orthopedic',    'experience': 12, 'location': 'Surat'},
        {'name': 'Dr. Priya Mehta',   'specialization': 'Dermatologist', 'experience': 7,  'location': 'Baroda'},
    ]
    return render(request, 'doctor/doctor_list.html', {'doctors': doctors})

# ---- doctor/urls.py ----
from django.urls import path
# from . import views
urlpatterns_example = [
    # path('', views.doctor_list, name='doctor_list'),
]

# ---- templates/doctor/doctor_list.html ----
TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Doctor List</title>
    <style>
        body { font-family: Arial, sans-serif; background: #f0f4f8; }
        .container { max-width: 800px; margin: 40px auto; }
        h1 { color: #2c3e50; }
        .card {
            background: white; padding: 20px; margin: 12px 0;
            border-radius: 8px; box-shadow: 0 2px 6px rgba(0,0,0,0.08);
            display: flex; justify-content: space-between;
        }
        .badge { background: #2980b9; color: white; padding: 3px 10px; border-radius: 12px; font-size: 12px; }
    </style>
</head>
<body>
<div class="container">
    <h1>Available Doctors</h1>
    {% for doctor in doctors %}
    <div class="card">
        <div>
            <h3>{{ doctor.name }}</h3>
            <span class="badge">{{ doctor.specialization }}</span>
            <p>{{ doctor.location }}</p>
        </div>
        <div>
            <p>Experience: {{ doctor.experience }} yrs</p>
        </div>
    </div>
    {% empty %}
        <p>No doctors available.</p>
    {% endfor %}
</div>
</body>
</html>
"""
