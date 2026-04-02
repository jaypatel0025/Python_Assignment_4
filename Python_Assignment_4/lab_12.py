"""
Lab 12: ORM and QuerySets
Perform CRUD operations using Django ORM.
"""

# doctor/models.py
from django.db import models

class Doctor(models.Model):
    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    experience = models.IntegerField()
    location = models.CharField(max_length=200)

    def __str__(self):
        return self.name

# Django Shell ORM operations (python manage.py shell):

ORM_EXAMPLES = """
from doctor.models import Doctor

# CREATE
Doctor.objects.create(name='Dr. Anjali', specialization='Cardiology', experience=10, location='Ahmedabad')

# READ - all records
all_doctors = Doctor.objects.all()

# READ - filter
cardiologists = Doctor.objects.filter(specialization='Cardiology')

# READ - single record
doc = Doctor.objects.get(id=1)

# UPDATE
doc.experience = 11
doc.save()

# DELETE
doc = Doctor.objects.get(id=1)
doc.delete()

# COUNT
Doctor.objects.count()

# ORDER BY
Doctor.objects.order_by('name')
Doctor.objects.order_by('-experience')  # descending
"""

print(ORM_EXAMPLES)
