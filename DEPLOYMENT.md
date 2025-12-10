# Deployment Guide for Diamond Price Dashboard

## Render Deployment Steps

### 1. Prepare Repository
```bash
# Navigate to your project directory
cd "c:\Users\user\OneDrive - Strathmore University\Diamond_Price"

# Initialize git if not already done
git init

# Add remote repository
git remote add origin https://github.com/benard3360-star/Diamond_App.git

# Add all files
git add .

# Commit changes
git commit -m "Prepare for deployment"

# Push to GitHub
git push -u origin main
```

### 2. Deploy on Render
1. Go to [Render Dashboard](https://dashboard.render.com)
2. Click "New +" → "Web Service"
3. Connect your GitHub repository: `benard3360-star/-diamond-price-dashboard`
4. Configure deployment settings:
   - **Name**: diamond-price-dashboard
   - **Root Directory**: diamond_app
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`

### 3. Environment Variables
Set the following environment variable in Render:
- **OPENAI_API_KEY**: Your OpenAI API key (for chatbot functionality)

### 4. Important Notes
- The app will be accessible at: `https://diamond-price-dashboard.onrender.com`
- Model files (.pkl) are included in the repository for deployment
- Static files are served from the `static/` directory
- Templates are in the `templates/` directory

### 5. Local Testing
```bash
cd diamond_app
pip install -r requirements.txt
python app.py
```

### 6. Troubleshooting
- If deployment fails, check Render logs
- Ensure all model files (.pkl) are present
- Verify Python version compatibility
- Check that all dependencies are in requirements.txt