"""
Practical 4: Create Django Project and Understand Directory Structure
"""

import os
import subprocess

# ---- Terminal Commands ----
SETUP_COMMANDS = """
pip install django
django-admin startproject doctorfinder
cd doctorfinder
python manage.py runserver
"""

# ---- Project Directory Structure ----
STRUCTURE = """
doctorfinder/
│
├── manage.py
│     └── Command-line utility for Django tasks
│         Usage: python manage.py runserver / migrate / createsuperuser
│
└── doctorfinder/        ← Same name as project (inner package)
    ├── __init__.py      ← Marks as Python package
    ├── settings.py      ← All configurations (DB, apps, static, templates)
    ├── urls.py          ← URL dispatcher (routing table)
    ├── asgi.py          ← For async deployment (Daphne, Uvicorn)
    └── wsgi.py          ← For sync deployment (Gunicorn, Apache)
"""

print(STRUCTURE)

# ---- settings.py key sections explained ----
SETTINGS_EXPLAINED = {
    'DEBUG': 'True in development, False in production',
    'ALLOWED_HOSTS': 'List of valid domain names for this project',
    'INSTALLED_APPS': 'All Django apps to include (built-in + custom)',
    'DATABASES': 'Database engine and connection details',
    'STATIC_URL': 'URL prefix for static files (CSS, JS, images)',
    'TEMPLATES': 'Template engine configuration',
    'SECRET_KEY': 'Cryptographic key — keep it secret in production!',
}

for key, val in SETTINGS_EXPLAINED.items():
    print(f"{key:20} → {val}")
