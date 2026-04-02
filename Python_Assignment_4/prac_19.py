"""
Practical 19: Social Authentication - Google and Facebook Login
Using django-allauth library.
"""

# pip install django-allauth

# ---- settings.py additions ----
INSTALLED_APPS_ADDITIONS = [
    'django.contrib.sites',
    'allauth',
    'allauth.account',
    'allauth.socialaccount',
    'allauth.socialaccount.providers.google',
    'allauth.socialaccount.providers.facebook',
]

SITE_ID = 1
LOGIN_REDIRECT_URL  = '/'
LOGOUT_REDIRECT_URL = '/accounts/login/'

AUTHENTICATION_BACKENDS = [
    'django.contrib.auth.backends.ModelBackend',
    'allauth.account.auth_backends.AuthenticationBackend',
]

SOCIALACCOUNT_PROVIDERS = {
    'google': {
        'SCOPE': ['profile', 'email'],
        'AUTH_PARAMS': {'access_type': 'online'},
        'APP': {
            'client_id': 'YOUR_GOOGLE_CLIENT_ID',
            'secret':    'YOUR_GOOGLE_SECRET',
            'key':       ''
        }
    },
    'facebook': {
        'METHOD': 'oauth2',
        'SCOPE': ['email', 'public_profile'],
        'APP': {
            'client_id': 'YOUR_FACEBOOK_APP_ID',
            'secret':    'YOUR_FACEBOOK_APP_SECRET',
            'key':       ''
        }
    }
}

# ---- doctorfinder/urls.py ----
URLS_ADDITION = """
from django.urls import path, include
urlpatterns = [
    path('accounts/', include('allauth.urls')),
]
"""

# ---- templates/doctor/login.html ----
LOGIN_HTML = """
{% load socialaccount %}
<!DOCTYPE html>
<html>
<head><title>Login - Doctor Finder</title></head>
<body style="font-family:Arial; max-width:400px; margin:80px auto; text-align:center;">
    <h2>Login to Doctor Finder</h2>

    <a href="{% provider_login_url 'google' %}"
       style="display:block; padding:12px; background:#dd4b39; color:white;
              margin:10px; border-radius:6px; text-decoration:none;">
        🔴 Login with Google
    </a>

    <a href="{% provider_login_url 'facebook' %}"
       style="display:block; padding:12px; background:#3b5998; color:white;
              margin:10px; border-radius:6px; text-decoration:none;">
        🔵 Login with Facebook
    </a>

    <hr style="margin:20px 0;">
    <p>Or use your username & password:</p>
    <form method="POST" action="/accounts/login/">
        {% csrf_token %}
        <input type="text"     name="login"    placeholder="Username" style="display:block; width:100%; padding:10px; margin:6px 0;"><br>
        <input type="password" name="password" placeholder="Password" style="display:block; width:100%; padding:10px; margin:6px 0;"><br>
        <button type="submit" style="padding:10px 30px; background:#2c3e50; color:white; border:none; border-radius:6px; cursor:pointer;">Login</button>
    </form>
</body>
</html>
"""

# Setup Instructions:
SETUP_NOTES = """
After settings.py changes:
1. python manage.py migrate
2. python manage.py createsuperuser
3. python manage.py runserver
4. Visit admin → Sites → Change 'example.com' to '127.0.0.1:8000'
5. Admin → Social Applications → Add Google/Facebook credentials
"""
print(SETUP_NOTES)
