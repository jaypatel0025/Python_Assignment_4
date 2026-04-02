"""
Lab 10: Form Validation using JavaScript
Implement JavaScript form validation for user registration.
"""

# templates/doctor/registration.html
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>User Registration</title>
    <style>
        .error { color: red; font-size: 13px; }
        input { margin-bottom: 5px; padding: 6px; width: 250px; }
    </style>
</head>
<body>
    <h2>User Registration</h2>
    <form id="regForm" method="POST">
        {% csrf_token %}
        Name: <input type="text" id="name" name="name"><br>
        <span class="error" id="nameErr"></span>

        Email: <input type="email" id="email" name="email"><br>
        <span class="error" id="emailErr"></span>

        Phone: <input type="text" id="phone" name="phone"><br>
        <span class="error" id="phoneErr"></span>

        Password: <input type="password" id="password" name="password"><br>
        <span class="error" id="passErr"></span>

        <button type="submit">Register</button>
    </form>

    <script>
        document.getElementById('regForm').addEventListener('submit', function(e) {
            let valid = true;

            const name = document.getElementById('name').value.trim();
            document.getElementById('nameErr').textContent =
                name ? '' : 'Name is required.';
            if (!name) valid = false;

            const email = document.getElementById('email').value.trim();
            const emailOk = /^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(email);
            document.getElementById('emailErr').textContent =
                emailOk ? '' : 'Enter a valid email.';
            if (!emailOk) valid = false;

            const phone = document.getElementById('phone').value.trim();
            const phoneOk = /^[0-9]{10}$/.test(phone);
            document.getElementById('phoneErr').textContent =
                phoneOk ? '' : 'Phone must be 10 digits.';
            if (!phoneOk) valid = false;

            const password = document.getElementById('password').value;
            document.getElementById('passErr').textContent =
                password.length >= 6 ? '' : 'Password must be at least 6 characters.';
            if (password.length < 6) valid = false;

            if (!valid) e.preventDefault();
        });
    </script>
</body>
</html>
"""
