"""
Practical 1: Django Project - "Welcome to Doctor Finder" Home Page
Renders an HTML file displaying "Welcome to Doctor Finder"
"""

# ---- SETUP COMMANDS (run in terminal) ----
# django-admin startproject doctorfinder
# cd doctorfinder
# python manage.py startapp home

# ---- home/views.py ----
from django.shortcuts import render

def index(request):
    return render(request, 'index.html')

# ---- home/urls.py ----
from django.urls import path
# from . import views
urlpatterns_home = [
    path('', None, name='index'),   # replace None with views.index
]

# ---- doctorfinder/urls.py ----
from django.contrib import admin
from django.urls import path, include
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('home.urls')),
]

# ---- templates/index.html (create folder: doctorfinder/templates/) ----
INDEX_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Doctor Finder</title>
</head>
<body>
    <h1>Welcome to Doctor Finder</h1>
    <p>Find the best doctors near you.</p>
</body>
</html>
"""

# ---- doctorfinder/settings.py changes ----
# 1. Add 'home' to INSTALLED_APPS
# 2. In TEMPLATES set: 'DIRS': [BASE_DIR / 'templates']

# Run: python manage.py runserver
# Visit: http://127.0.0.1:8000/
