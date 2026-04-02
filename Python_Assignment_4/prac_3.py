"""
Practical 3: Patient Registration Form with JavaScript Validation
Django project with client-side JS validation for patient registration.
"""

# ---- templates/registration.html ----
REGISTRATION_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Patient Registration</title>
    <style>
        body { font-family: Arial, sans-serif; background: #f5f5f5; }
        .container {
            max-width: 480px; margin: 50px auto;
            background: white; padding: 32px;
            border-radius: 10px; box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        }
        h2 { color: #2c3e50; margin-bottom: 20px; }
        label { display: block; font-size: 14px; margin-bottom: 4px; color: #555; }
        input {
            width: 100%; padding: 10px; margin-bottom: 4px;
            border: 1px solid #ddd; border-radius: 6px; font-size: 14px;
        }
        .error { color: red; font-size: 12px; margin-bottom: 10px; display: block; }
        .btn {
            width: 100%; padding: 12px;
            background: #2980b9; color: white;
            border: none; border-radius: 6px;
            font-size: 16px; cursor: pointer;
        }
        .btn:hover { background: #1f6190; }
    </style>
</head>
<body>
<div class="container">
    <h2>Patient Registration</h2>
    <form id="regForm" method="POST" action="">
        {% csrf_token %}
        <label>Full Name</label>
        <input type="text" id="name" name="name" placeholder="Enter full name">
        <span class="error" id="nameErr"></span>

        <label>Email Address</label>
        <input type="text" id="email" name="email" placeholder="Enter email">
        <span class="error" id="emailErr"></span>

        <label>Phone Number</label>
        <input type="text" id="phone" name="phone" placeholder="10-digit phone">
        <span class="error" id="phoneErr"></span>

        <label>Date of Birth</label>
        <input type="date" id="dob" name="dob">
        <span class="error" id="dobErr"></span>

        <label>Password</label>
        <input type="password" id="password" name="password" placeholder="Min 6 characters">
        <span class="error" id="passErr"></span>

        <button type="submit" class="btn">Register</button>
    </form>
</div>

<script>
    function showError(id, msg) {
        document.getElementById(id).textContent = msg;
    }
    function clearErrors() {
        ['nameErr','emailErr','phoneErr','dobErr','passErr'].forEach(id => {
            document.getElementById(id).textContent = '';
        });
    }

    document.getElementById('regForm').addEventListener('submit', function(e) {
        clearErrors();
        let valid = true;

        const name = document.getElementById('name').value.trim();
        if (!name) { showError('nameErr', 'Full name is required.'); valid = false; }

        const email = document.getElementById('email').value.trim();
        if (!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(email)) {
            showError('emailErr', 'Enter a valid email address.'); valid = false;
        }

        const phone = document.getElementById('phone').value.trim();
        if (!/^[0-9]{10}$/.test(phone)) {
            showError('phoneErr', 'Phone must be exactly 10 digits.'); valid = false;
        }

        const dob = document.getElementById('dob').value;
        if (!dob) { showError('dobErr', 'Date of birth is required.'); valid = false; }

        const password = document.getElementById('password').value;
        if (password.length < 6) {
            showError('passErr', 'Password must be at least 6 characters.'); valid = false;
        }

        if (!valid) e.preventDefault();
    });
</script>
</body>
</html>
"""

# ---- home/views.py ----
from django.shortcuts import render

def register(request):
    success = False
    if request.method == 'POST':
        success = True
    return render(request, 'registration.html', {'success': success})
