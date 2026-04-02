"""
Practical 18: Deploy Doctor Finder on PythonAnywhere
"""

GUIDE = """
===================================================================
  DEPLOYING DOCTOR FINDER ON PYTHONANYWHERE - COMPLETE GUIDE
===================================================================

PRE-REQUISITES:
- Doctor Finder project pushed to GitHub
- PythonAnywhere account (free at pythonanywhere.com)

STEP 1: Sign up & open Bash console
--------------------------------------
1. Go to https://www.pythonanywhere.com
2. Sign up (free account is fine for learning)
3. Dashboard → 'Bash' console

STEP 2: Clone your project
-----------------------------
git clone https://github.com/YOUR_USERNAME/doctor-finder.git
cd doctor-finder

STEP 3: Create virtual environment
-------------------------------------
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

STEP 4: Update settings.py for production
-------------------------------------------
# Change these values:
DEBUG = False
ALLOWED_HOSTS = ['yourusername.pythonanywhere.com']
STATIC_ROOT = BASE_DIR / 'staticfiles'

STEP 5: Run migrations & collect static
------------------------------------------
python manage.py migrate
python manage.py collectstatic
python manage.py createsuperuser

STEP 6: Configure Web App on PythonAnywhere
---------------------------------------------
1. Dashboard → 'Web' tab → 'Add a new web app'
2. Choose 'Manual configuration' → Python 3.10
3. Set:
   Source code: /home/yourusername/doctor-finder
   Virtualenv:  /home/yourusername/doctor-finder/venv

STEP 7: Edit WSGI file (link provided in Web tab)
---------------------------------------------------
Replace content with:

import sys, os
from django.core.wsgi import get_wsgi_application

path = '/home/yourusername/doctor-finder'
if path not in sys.path:
    sys.path.insert(0, path)

os.environ['DJANGO_SETTINGS_MODULE'] = 'doctorfinder.settings'
application = get_wsgi_application()

STEP 8: Configure static files (in Web tab)
----------------------------------------------
URL: /static/
Directory: /home/yourusername/doctor-finder/staticfiles

STEP 9: Reload and visit
--------------------------
Click 'Reload yourusername.pythonanywhere.com'
Visit: https://yourusername.pythonanywhere.com

STEP 10: Update deployed site after changes
---------------------------------------------
git pull
python manage.py migrate
python manage.py collectstatic --noinput
(Reload from Web tab)
"""

print(GUIDE)
