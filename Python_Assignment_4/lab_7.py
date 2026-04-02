"""
Lab 7: MVT Pattern Architecture
Build a Django app showcasing the Model-View-Template pattern.
"""

# MODEL — doctor/models.py
from django.db import models

class Doctor(models.Model):
    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    experience = models.IntegerField(default=0)
    available = models.BooleanField(default=True)

    def __str__(self):
        return self.name

# VIEW — doctor/views.py
from django.shortcuts import render
# from .models import Doctor  # uncomment in real project

def doctor_info(request):
    doctors = [
        {'name': 'Dr. Meera Patel', 'specialization': 'Dermatologist', 'experience': 8},
        {'name': 'Dr. Rahul Shah', 'specialization': 'Orthopedic', 'experience': 12},
    ]
    return render(request, 'doctor/doctor_info.html', {'doctors': doctors})

# TEMPLATE — templates/doctor/doctor_info.html
TEMPLATE = """
<!DOCTYPE html>
<html>
<head><title>Doctor Information</title></head>
<body>
    <h1>Our Doctors</h1>
    {% for doctor in doctors %}
    <div>
        <h3>{{ doctor.name }}</h3>
        <p>Specialization: {{ doctor.specialization }}</p>
        <p>Experience: {{ doctor.experience }} years</p>
    </div>
    {% endfor %}
</body>
</html>
"""

# MVT Flow:
# 1. User requests URL → urls.py routes to VIEW
# 2. VIEW fetches data from MODEL
# 3. VIEW passes data to TEMPLATE
# 4. TEMPLATE renders HTML → sent to browser
