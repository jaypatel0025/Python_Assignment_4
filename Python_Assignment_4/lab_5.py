"""
Lab 5: Virtual Environment
Set up a virtual environment for a Django project.
"""

# Commands to run in terminal (not Python code):

STEPS = """
# 1. Install virtualenv (if not already installed)
pip install virtualenv

# 2. Create a virtual environment named 'venv'
python -m venv venv

# 3. Activate the virtual environment
#    On Windows:
venv\\Scripts\\activate
#    On macOS/Linux:
source venv/bin/activate

# 4. Install Django inside the virtual environment
pip install django

# 5. Verify installation
python -m django --version

# 6. Create Django project inside activated venv
django-admin startproject doctorfinder

# 7. Deactivate when done
deactivate
"""

print(STEPS)

# Verifying virtual environment in Python:
import sys

def check_venv():
    if sys.prefix != sys.base_prefix:
        print("Virtual environment is ACTIVE")
        print(f"Python path: {sys.executable}")
    else:
        print("No virtual environment active")

check_venv()
