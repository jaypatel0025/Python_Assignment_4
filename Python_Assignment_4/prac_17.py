"""
Practical 17: Step-by-Step Guide to Deploy Doctor Finder on GitHub
"""

GUIDE = """
=============================================================
  DEPLOYING DOCTOR FINDER TO GITHUB - COMPLETE GUIDE
=============================================================

STEP 1: Install Git
--------------------
Download from: https://git-scm.com/downloads
Verify: git --version

STEP 2: Configure Git (first time only)
-----------------------------------------
git config --global user.name "Your Name"
git config --global user.email "you@email.com"

STEP 3: Create .gitignore file (in project root)
--------------------------------------------------
Create a file named .gitignore with this content:

venv/
__pycache__/
*.pyc
*.pyo
.env
db.sqlite3
media/
staticfiles/
.DS_Store
*.log

STEP 4: Create requirements.txt
---------------------------------
pip freeze > requirements.txt

STEP 5: Initialize git repository
-----------------------------------
cd doctorfinder
git init
git add .
git commit -m "Initial commit: Doctor Finder project"

STEP 6: Create GitHub repository
----------------------------------
1. Go to https://github.com
2. Click '+' → 'New Repository'
3. Name: doctor-finder
4. Keep it Public (or Private)
5. Do NOT initialize with README (we already have code)
6. Click 'Create Repository'

STEP 7: Push to GitHub
------------------------
git remote add origin https://github.com/YOUR_USERNAME/doctor-finder.git
git branch -M main
git push -u origin main

STEP 8: Verify on GitHub
--------------------------
Visit: https://github.com/YOUR_USERNAME/doctor-finder

STEP 9: Future updates workflow
---------------------------------
git add .
git commit -m "Added doctor profile feature"
git push

USEFUL COMMANDS:
-----------------
git status          → Check what changed
git log --oneline   → View commit history
git diff            → See changes in detail
git branch          → List branches
git checkout -b feature-xyz  → Create new branch
"""

print(GUIDE)
