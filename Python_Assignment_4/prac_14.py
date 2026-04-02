"""
Practical 14: AJAX CRUD for Doctor Profiles (No Page Refresh)
"""

# ---- doctor/views.py ----
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.shortcuts import render
# from .models import Doctor

def ajax_dashboard(request):
    return render(request, 'doctor/ajax_crud.html')

@csrf_exempt
@require_http_methods(["POST"])
def ajax_add_doctor(request):
    data = json.loads(request.body)
    # doc = Doctor.objects.create(
    #     name=data['name'],
    #     specialization=data['specialization'],
    #     experience=int(data['experience'])
    # )
    return JsonResponse({'id': 1, 'name': data['name'], 'message': 'Doctor added successfully!'})

@csrf_exempt
@require_http_methods(["GET"])
def ajax_get_doctors(request):
    # doctors = list(Doctor.objects.values('id', 'name', 'specialization', 'experience'))
    doctors = [{'id': 1, 'name': 'Dr. Sample', 'specialization': 'General', 'experience': 5}]
    return JsonResponse({'doctors': doctors})

@csrf_exempt
@require_http_methods(["DELETE"])
def ajax_delete_doctor(request, pk):
    # Doctor.objects.filter(id=pk).delete()
    return JsonResponse({'message': f'Doctor {pk} deleted.'})

# ---- templates/doctor/ajax_crud.html ----
AJAX_HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>AJAX Doctor CRUD</title>
    <style>
        body { font-family: Arial, sans-serif; padding: 30px; }
        input { padding: 8px; margin: 4px; border: 1px solid #ccc; border-radius: 4px; }
        button { padding: 8px 16px; background: #2980b9; color: white; border: none; border-radius: 4px; cursor: pointer; }
        #doctorTable { margin-top: 20px; border-collapse: collapse; width: 100%; }
        #doctorTable th, td { padding: 10px; border: 1px solid #ddd; }
        #message { color: green; margin: 10px 0; }
    </style>
</head>
<body>
    <h2>Doctor Management (AJAX)</h2>
    <input type="text" id="dname" placeholder="Name">
    <input type="text" id="dspec" placeholder="Specialization">
    <input type="number" id="dexp"  placeholder="Experience (yrs)">
    <button onclick="addDoctor()">Add Doctor</button>
    <div id="message"></div>

    <table id="doctorTable">
        <thead><tr><th>Name</th><th>Specialization</th><th>Experience</th><th>Action</th></tr></thead>
        <tbody id="tableBody"></tbody>
    </table>

    <script>
        loadDoctors();

        async function loadDoctors() {
            const res = await fetch('/ajax/doctors/');
            const data = await res.json();
            const tbody = document.getElementById('tableBody');
            tbody.innerHTML = '';
            data.doctors.forEach(d => {
                tbody.innerHTML += `<tr id="row${d.id}">
                    <td>${d.name}</td><td>${d.specialization}</td><td>${d.experience} yrs</td>
                    <td><button onclick="deleteDoctor(${d.id})">Delete</button></td>
                </tr>`;
            });
        }

        async function addDoctor() {
            const data = {
                name: document.getElementById('dname').value,
                specialization: document.getElementById('dspec').value,
                experience: document.getElementById('dexp').value
            };
            const res = await fetch('/ajax/add/', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify(data)
            });
            const result = await res.json();
            document.getElementById('message').textContent = result.message;
            loadDoctors();
        }

        async function deleteDoctor(id) {
            await fetch('/ajax/delete/' + id + '/', { method: 'DELETE' });
            document.getElementById('row' + id)?.remove();
        }
    </script>
</body>
</html>
"""
