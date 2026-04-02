"""
Lab 18: Live Project Deployment (PythonAnywhere)
Deploy Django project on PythonAnywhere.
"""

DEPLOYMENT_STEPS = """
# ==========================================
# DEPLOYING TO PYTHONANYWHERE
# ==========================================

# 1. Sign up at www.pythonanywhere.com

# 2. Open a Bash console on PythonAnywhere

# 3. Clone your GitHub repository
git clone https://github.com/yourusername/doctor-finder.git

# 4. Create virtual environment
cd doctor-finder
python3 -m venv venv
source venv/bin/activate

# 5. Install dependencies
pip install -r requirements.txt

# 6. Configure settings.py for production
ALLOWED_HOSTS = ['yourusername.pythonanywhere.com']
DEBUG = False

# 7. Collect static files
python manage.py collectstatic

# 8. Run migrations
python manage.py migrate

# 9. Configure Web App on PythonAnywhere dashboard:
#    - Go to 'Web' tab
#    - Click 'Add new web app'
#    - Choose 'Manual Configuration'
#    - Set source code path: /home/yourusername/doctor-finder
#    - Set virtualenv path: /home/yourusername/doctor-finder/venv
#    - Edit WSGI file (provided by PythonAnywhere)

# WSGI file content:
WSGI_CONTENT = '''
import sys
import os
from django.core.wsgi import get_wsgi_application

path = '/home/yourusername/doctor-finder'
if path not in sys.path:
    sys.path.append(path)

os.environ['DJANGO_SETTINGS_MODULE'] = 'doctorfinder.settings'
application = get_wsgi_application()
'''

# 10. Reload the web app from the dashboard
# Visit: yourusername.pythonanywhere.com
"""

print(DEPLOYMENT_STEPS)
