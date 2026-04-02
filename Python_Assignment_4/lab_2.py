"""
Lab 2: CSS in Python
Create a CSS file to style a basic HTML template in Django.
"""

# folder structure:
# doctorfinder/
#   static/
#     css/
#       style.css
#   templates/
#     doctor_profile.html

# static/css/style.css
CSS_CONTENT = """
body {
    font-family: Arial, sans-serif;
    background-color: #f0f8ff;
    margin: 0;
    padding: 0;
}

.profile-card {
    width: 350px;
    margin: 50px auto;
    background: white;
    border-radius: 10px;
    box-shadow: 0 4px 8px rgba(0,0,0,0.1);
    padding: 20px;
    text-align: center;
}

.profile-card h2 {
    color: #2c3e50;
}

.profile-card p {
    color: #555;
}

.badge {
    background-color: #3498db;
    color: white;
    padding: 4px 10px;
    border-radius: 20px;
    font-size: 13px;
}
"""

# templates/doctor_profile.html
HTML_TEMPLATE = """
{% load static %}
<!DOCTYPE html>
<html>
<head>
    <title>Doctor Profile</title>
    <link rel="stylesheet" href="{% static 'css/style.css' %}">
</head>
<body>
    <div class="profile-card">
        <h2>Dr. Anjali Sharma</h2>
        <span class="badge">Cardiologist</span>
        <p>Experience: 10 Years</p>
        <p>Location: Ahmedabad, Gujarat</p>
    </div>
</body>
</html>
"""

# home/views.py
from django.shortcuts import render

def doctor_profile(request):
    return render(request, 'doctor_profile.html')

# settings.py — add STATICFILES_DIRS:
# STATICFILES_DIRS = [BASE_DIR / 'static']
