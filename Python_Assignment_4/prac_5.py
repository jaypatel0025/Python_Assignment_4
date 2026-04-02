"""
Practical 5: Create and Activate Virtual Environment, Then Install Django
"""

# ---- Complete Step-by-Step Guide ----

GUIDE = """
============================================================
  VIRTUAL ENVIRONMENT SETUP FOR DJANGO - DOCTOR FINDER
============================================================

STEP 1: Install virtualenv
--------------------------
pip install virtualenv

STEP 2: Create a virtual environment
--------------------------------------
python -m venv venv

STEP 3: Activate the virtual environment
------------------------------------------
Windows (CMD):        venv\\Scripts\\activate
Windows (PowerShell): venv\\Scripts\\Activate.ps1
macOS / Linux:        source venv/bin/activate

You will see (venv) in your terminal prompt when active.

STEP 4: Install Django inside the venv
----------------------------------------
pip install django
pip install pillow       # for image handling
pip install mysqlclient  # optional: if using MySQL

STEP 5: Verify Django installation
-------------------------------------
python -m django --version

STEP 6: Create your Django project
-------------------------------------
django-admin startproject doctorfinder
cd doctorfinder

STEP 7: Save dependencies
---------------------------
pip freeze > requirements.txt

STEP 8: Deactivate when done
------------------------------
deactivate
"""

print(GUIDE)

# Python verification script:
import sys

print("\\n=== Environment Check ===")
print(f"Python version : {sys.version}")
print(f"Executable path: {sys.executable}")

if sys.prefix != sys.base_prefix:
    print("Status         : Virtual environment is ACTIVE ✓")
else:
    print("Status         : No virtual environment active ✗")

try:
    import django
    print(f"Django version : {django.__version__} ✓")
except ImportError:
    print("Django         : NOT installed ✗")
