"""
Lab 3: JavaScript with Python
Create a Django project with JavaScript-enabled form validation.
"""

# templates/register.html
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Patient Registration</title>
</head>
<body>
    <h2>Patient Registration</h2>
    <form id="regForm" method="POST" action="/register/">
        {% csrf_token %}
        <label>Name:</label>
        <input type="text" id="name" name="name"><br><br>
        <label>Email:</label>
        <input type="email" id="email" name="email"><br><br>
        <label>Phone:</label>
        <input type="text" id="phone" name="phone"><br><br>
        <span id="error" style="color:red;"></span><br>
        <button type="submit">Register</button>
    </form>

    <script>
        document.getElementById('regForm').addEventListener('submit', function(e) {
            const name = document.getElementById('name').value.trim();
            const email = document.getElementById('email').value.trim();
            const phone = document.getElementById('phone').value.trim();
            const error = document.getElementById('error');

            if (!name || !email || !phone) {
                e.preventDefault();
                error.textContent = 'All fields are required.';
                return;
            }

            const emailPattern = /^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/;
            if (!emailPattern.test(email)) {
                e.preventDefault();
                error.textContent = 'Enter a valid email address.';
                return;
            }

            const phonePattern = /^[0-9]{10}$/;
            if (!phonePattern.test(phone)) {
                e.preventDefault();
                error.textContent = 'Phone must be 10 digits.';
                return;
            }

            error.textContent = '';
        });
    </script>
</body>
</html>
"""

# home/views.py
from django.shortcuts import render

def register(request):
    return render(request, 'register.html')
