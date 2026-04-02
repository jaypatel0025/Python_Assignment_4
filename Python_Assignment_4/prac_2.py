"""
Practical 2: Doctor Profile Page with Custom CSS Styling
Displays a styled doctor profile using Django + CSS.
"""

# ---- static/css/doctor.css ----
DOCTOR_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600&display=swap');

* { box-sizing: border-box; margin: 0; padding: 0; }

body {
    font-family: 'Poppins', sans-serif;
    background: linear-gradient(135deg, #e0f7fa, #b2ebf2);
    min-height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
}

.profile-card {
    background: white;
    border-radius: 16px;
    padding: 40px;
    width: 360px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.12);
    text-align: center;
}

.avatar {
    width: 100px;
    height: 100px;
    border-radius: 50%;
    background: #0097a7;
    margin: 0 auto 16px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 36px;
    color: white;
}

.profile-card h2 { color: #004d61; font-weight: 600; margin-bottom: 6px; }

.badge {
    display: inline-block;
    background: #e0f2f1;
    color: #00695c;
    padding: 4px 14px;
    border-radius: 20px;
    font-size: 13px;
    font-weight: 600;
    margin-bottom: 20px;
}

.info-row {
    display: flex;
    justify-content: space-between;
    padding: 10px 0;
    border-bottom: 1px solid #f0f0f0;
    color: #555;
    font-size: 14px;
}

.info-row span:first-child { font-weight: 600; color: #333; }

.btn {
    display: block;
    margin-top: 24px;
    padding: 12px;
    background: #0097a7;
    color: white;
    border: none;
    border-radius: 8px;
    width: 100%;
    font-size: 15px;
    cursor: pointer;
    transition: background 0.2s;
}

.btn:hover { background: #00838f; }
"""

# ---- templates/doctor_profile.html ----
PROFILE_HTML = """
{% load static %}
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Doctor Profile</title>
    <link rel="stylesheet" href="{% static 'css/doctor.css' %}">
</head>
<body>
    <div class="profile-card">
        <div class="avatar">👨‍⚕️</div>
        <h2>Dr. Anjali Sharma</h2>
        <span class="badge">Cardiologist</span>
        <div class="info-row"><span>Experience</span><span>10 Years</span></div>
        <div class="info-row"><span>Hospital</span><span>Apollo, Ahmedabad</span></div>
        <div class="info-row"><span>Timings</span><span>Mon–Sat, 9AM–5PM</span></div>
        <div class="info-row"><span>Fee</span><span>₹500</span></div>
        <button class="btn">Book Appointment</button>
    </div>
</body>
</html>
"""

# ---- home/views.py ----
from django.shortcuts import render

def doctor_profile(request):
    return render(request, 'doctor_profile.html')
