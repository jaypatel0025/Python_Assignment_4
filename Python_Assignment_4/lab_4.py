"""
Lab 4: Django Introduction
Use Django's built-in tools to render a simple webpage.
"""

# Step-by-step Django project setup:

# 1. Install Django
#    pip install django

# 2. Create project
#    django-admin startproject doctorfinder
#    cd doctorfinder

# 3. Run development server
#    python manage.py runserver
#    Visit: http://127.0.0.1:8000/

# 4. Directory structure explained:
DIRECTORY_STRUCTURE = """
doctorfinder/
├── manage.py              # CLI utility to manage the project
├── doctorfinder/
│   ├── __init__.py        # Marks this directory as a Python package
│   ├── settings.py        # Project configuration (DB, apps, static files)
│   ├── urls.py            # URL declarations (routing table)
│   ├── asgi.py            # ASGI entry-point for async servers
│   └── wsgi.py            # WSGI entry-point for production servers
"""

# home/views.py
from django.http import HttpResponse

def home(request):
    return HttpResponse("<h1>Welcome to Doctor Finder</h1>")

# doctorfinder/urls.py
from django.contrib import admin
from django.urls import path
from home import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
]
