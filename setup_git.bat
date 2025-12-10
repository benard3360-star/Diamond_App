@echo off
echo Setting up Git repository for deployment...

cd /d "c:\Users\user\OneDrive - Strathmore University\Diamond_Price"

echo Initializing Git repository...
git init

echo Adding remote repository...
git remote add origin https://github.com/benard3360-star/Diamond_App.git

echo Adding all files...
git add .

echo Committing changes...
git commit -m "Initial commit: Diamond Price Dashboard ready for deployment"

echo Pushing to GitHub...
git push -u origin main

echo.
echo Setup complete! Your repository is ready for Render deployment.
echo.
echo Next steps:
echo 1. Go to https://dashboard.render.com
echo 2. Create new Web Service
echo 3. Connect your GitHub repository
echo 4. Set Root Directory to: diamond_app
echo 5. Set Build Command to: pip install -r requirements.txt
echo 6. Set Start Command to: gunicorn app:app
echo 7. Add OPENAI_API_KEY environment variable
echo.
pause