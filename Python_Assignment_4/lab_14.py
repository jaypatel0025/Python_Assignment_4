"""
Lab 14: CRUD Operations using AJAX
Implement AJAX in Django for CRUD without page refresh.
"""

# doctor/models.py
from django.db import models

class Doctor(models.Model):
    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    experience = models.IntegerField()

# doctor/views.py
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Doctor

def doctor_list(request):
    from django.shortcuts import render
    return render(request, 'doctor/ajax_crud.html')

@csrf_exempt
def ajax_add(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        doc = Doctor.objects.create(
            name=data['name'],
            specialization=data['specialization'],
            experience=data['experience']
        )
        return JsonResponse({'id': doc.id, 'name': doc.name, 'message': 'Doctor added'})

@csrf_exempt
def ajax_delete(request, pk):
    if request.method == 'DELETE':
        Doctor.objects.filter(id=pk).delete()
        return JsonResponse({'message': 'Doctor deleted'})

# JavaScript fetch example (in template):
JS_EXAMPLE = """
// Add doctor via AJAX
async function addDoctor() {
    const data = {
        name: document.getElementById('name').value,
        specialization: document.getElementById('spec').value,
        experience: parseInt(document.getElementById('exp').value)
    };
    const response = await fetch('/ajax/add/', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify(data)
    });
    const result = await response.json();
    console.log(result.message);
}
"""
