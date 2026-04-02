"""
Practical 10: JavaScript Form Validation - Email and Phone
"""

# ---- templates/doctor/validated_form.html ----
FORM_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Patient Registration</title>
    <style>
        * { box-sizing: border-box; }
        body { font-family: 'Segoe UI', sans-serif; background: #eef2f7; }
        .form-box {
            max-width: 480px; margin: 60px auto;
            background: white; padding: 36px;
            border-radius: 12px; box-shadow: 0 6px 20px rgba(0,0,0,0.1);
        }
        h2 { margin-bottom: 24px; color: #2c3e50; }
        .field { margin-bottom: 16px; }
        label { display: block; font-size: 13px; font-weight: 600; margin-bottom: 5px; color: #444; }
        input {
            width: 100%; padding: 10px 12px;
            border: 1px solid #ddd; border-radius: 6px; font-size: 14px;
        }
        input.invalid { border-color: #e74c3c; }
        input.valid { border-color: #27ae60; }
        .msg { font-size: 12px; margin-top: 4px; }
        .msg.error { color: #e74c3c; }
        .msg.success { color: #27ae60; }
        .submit-btn {
            width: 100%; padding: 12px;
            background: #2980b9; color: white;
            border: none; border-radius: 8px;
            font-size: 16px; cursor: pointer;
            transition: background 0.2s;
        }
        .submit-btn:hover { background: #1f618d; }
    </style>
</head>
<body>
<div class="form-box">
    <h2>Patient Registration</h2>
    <form id="regForm" method="POST">
        {% csrf_token %}

        <div class="field">
            <label>Full Name</label>
            <input type="text" id="name" name="name" oninput="validateName()">
            <div class="msg" id="nameMsg"></div>
        </div>

        <div class="field">
            <label>Email Address</label>
            <input type="text" id="email" name="email" oninput="validateEmail()">
            <div class="msg" id="emailMsg"></div>
        </div>

        <div class="field">
            <label>Phone Number</label>
            <input type="text" id="phone" name="phone" maxlength="10" oninput="validatePhone()">
            <div class="msg" id="phoneMsg"></div>
        </div>

        <div class="field">
            <label>Password</label>
            <input type="password" id="password" name="password" oninput="validatePassword()">
            <div class="msg" id="passMsg"></div>
        </div>

        <button type="submit" class="submit-btn">Register Now</button>
    </form>
</div>

<script>
    function setField(id, msgId, ok, errText) {
        const input = document.getElementById(id);
        const msg = document.getElementById(msgId);
        input.className = ok ? 'valid' : 'invalid';
        msg.className = 'msg ' + (ok ? 'success' : 'error');
        msg.textContent = ok ? '✓ Looks good!' : errText;
        return ok;
    }

    function validateName() {
        const v = document.getElementById('name').value.trim();
        return setField('name', 'nameMsg', v.length >= 2, 'Name must be at least 2 characters.');
    }
    function validateEmail() {
        const v = document.getElementById('email').value.trim();
        const ok = /^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(v);
        return setField('email', 'emailMsg', ok, 'Enter a valid email (e.g. user@mail.com).');
    }
    function validatePhone() {
        const v = document.getElementById('phone').value.trim();
        return setField('phone', 'phoneMsg', /^[6-9][0-9]{9}$/.test(v), 'Enter a valid 10-digit Indian phone number.');
    }
    function validatePassword() {
        const v = document.getElementById('password').value;
        return setField('password', 'passMsg', v.length >= 6, 'Password must be at least 6 characters.');
    }

    document.getElementById('regForm').addEventListener('submit', function(e) {
        const ok = validateName() & validateEmail() & validatePhone() & validatePassword();
        if (!ok) e.preventDefault();
    });
</script>
</body>
</html>
"""
