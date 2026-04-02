"""
Lab 17: GitHub Project Deployment
Deploy Django project to GitHub for version control.
"""

# Step-by-step guide:

STEPS = """
# ==========================================
# DEPLOYING DOCTOR FINDER TO GITHUB
# ==========================================

# 1. Initialize Git in project folder
cd doctorfinder
git init

# 2. Create .gitignore file (important!)
# Add to .gitignore:
# venv/
# __pycache__/
# *.pyc
# db.sqlite3
# .env
# media/

# 3. Create requirements.txt
pip freeze > requirements.txt

# 4. Add files to staging
git add .

# 5. Commit
git commit -m "Initial commit - Doctor Finder project"

# 6. Create GitHub repo (on github.com)
# Click 'New Repository' → name it 'doctor-finder' → Create

# 7. Link local repo to GitHub
git remote add origin https://github.com/yourusername/doctor-finder.git

# 8. Push to GitHub
git branch -M main
git push -u origin main

# 9. For future updates:
git add .
git commit -m "Your commit message"
git push
"""

print(STEPS)

# .gitignore content:
GITIGNORE = """
venv/
__pycache__/
*.pyc
*.pyo
.env
db.sqlite3
media/
staticfiles/
.DS_Store
"""
