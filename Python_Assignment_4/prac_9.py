"""
Practical 9: URL Routing - Navigate Between Home, Profile, and Contact Pages
"""

# ---- doctor/urls.py ----
from django.urls import path
# from . import views

urlpatterns = [
    # path('',          views.home,    name='home'),
    # path('profile/',  views.profile, name='profile'),
    # path('contact/',  views.contact, name='contact'),
]

# ---- doctorfinder/urls.py ----
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('doctor.urls')),
]

# ---- doctor/views.py ----
from django.shortcuts import render

def home(request):
    return render(request, 'doctor/home.html')

def profile(request):
    doctor = {
        'name': 'Dr. Anjali Sharma',
        'specialization': 'Cardiologist',
        'experience': 10,
        'hospital': 'Apollo Hospital',
        'location': 'Ahmedabad, Gujarat',
    }
    return render(request, 'doctor/profile.html', {'doctor': doctor})

def contact(request):
    return render(request, 'doctor/contact.html')

# ---- Base Template: templates/doctor/base.html ----
BASE_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Doctor Finder - {% block title %}{% endblock %}</title>
    <style>
        nav { background:#2c3e50; padding:14px; }
        nav a { color:white; margin:0 14px; text-decoration:none; font-weight:bold; }
        nav a:hover { color:#3498db; }
        .content { max-width:900px; margin:40px auto; padding:0 20px; }
    </style>
</head>
<body>
    <nav>
        <a href="{% url 'home' %}">🏠 Home</a>
        <a href="{% url 'profile' %}">👨‍⚕️ Profile</a>
        <a href="{% url 'contact' %}">📞 Contact</a>
    </nav>
    <div class="content">
        {% block content %}{% endblock %}
    </div>
</body>
</html>
"""

# ---- templates/doctor/home.html ----
HOME_HTML = """
{% extends 'doctor/base.html' %}
{% block title %}Home{% endblock %}
{% block content %}
    <h1>Welcome to Doctor Finder</h1>
    <p>Find the best doctors in your city.</p>
{% endblock %}
"""
