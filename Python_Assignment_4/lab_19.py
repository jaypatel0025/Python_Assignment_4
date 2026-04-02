"""
Lab 19: Social Authentication
Implement Google and Facebook login using django-allauth.
"""

# Install:
# pip install django-allauth

# settings.py additions:
INSTALLED_APPS_ADDITIONS = [
    'django.contrib.sites',
    'allauth',
    'allauth.account',
    'allauth.socialaccount',
    'allauth.socialaccount.providers.google',
    'allauth.socialaccount.providers.facebook',
]

SETTINGS_ADDITIONS = {
    'SITE_ID': 1,
    'AUTHENTICATION_BACKENDS': [
        'django.contrib.auth.backends.ModelBackend',
        'allauth.account.auth_backends.AuthenticationBackend',
    ],
    'LOGIN_REDIRECT_URL': '/',
    'LOGOUT_REDIRECT_URL': '/',
}

SOCIALACCOUNT_PROVIDERS = {
    'google': {
        'SCOPE': ['profile', 'email'],
        'AUTH_PARAMS': {'access_type': 'online'},
        'APP': {
            'client_id': 'your-google-client-id',
            'secret': 'your-google-secret',
        }
    },
    'facebook': {
        'METHOD': 'oauth2',
        'SCOPE': ['email', 'public_profile'],
        'APP': {
            'client_id': 'your-facebook-app-id',
            'secret': 'your-facebook-secret',
        }
    }
}

# urls.py
URLS_EXAMPLE = """
from django.urls import path, include
urlpatterns = [
    path('accounts/', include('allauth.urls')),
]
"""

# template login page:
LOGIN_TEMPLATE = """
{% load socialaccount %}
<a href="{% provider_login_url 'google' %}">Login with Google</a>
<a href="{% provider_login_url 'facebook' %}">Login with Facebook</a>
"""

# Run migrations after setup:
# python manage.py migrate
# Then in Admin: add Social Application with Google/Facebook credentials
