"""
Lab 1: HTML in Python
Render an HTML file using Django's template system.
"""

# Step 1: Create Django project
# Run in terminal:
#   django-admin startproject doctorfinder
#   cd doctorfinder
#   python manage.py startapp home

# home/views.py
from django.shortcuts import render

def index(request):
    return render(request, 'index.html')

# home/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
]

# doctorfinder/urls.py
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('home.urls')),
]

# templates/index.html  (create templates/ folder inside home/)
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Doctor Finder</title>
</head>
<body>
    <h1>Welcome to Doctor Finder</h1>
</body>
</html>
"""

# settings.py — add to INSTALLED_APPS: 'home'
# settings.py — update TEMPLATES DIRS:
# 'DIRS': [BASE_DIR / 'templates'],

# Run server:
# python manage.py runserver
