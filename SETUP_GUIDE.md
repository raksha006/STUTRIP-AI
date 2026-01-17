# 🚀 StuTrip AI - Quick Setup Guide

## One-Time Setup (5 minutes)

### Step 1: Open Command Prompt
```
Win + R → type "cmd" → press Enter
```

### Step 2: Go to Project Folder
```bash
cd "c:\Users\raksh\OneDrive\Desktop\RAKSHA . PERSONAL\ai planner"
```

### Step 3: Create Virtual Environment
```bash
python -m venv venv
```

### Step 4: Activate Virtual Environment
```bash
venv\Scripts\activate
```
You should see `(venv)` at the start of your prompt.

### Step 5: Install Required Packages
```bash
pip install -r requirements.txt
```

### Step 6: Get Your Gemini API Key
1. Go to: https://makersuite.google.com/app/apikey
2. Sign in with Google
3. Click "Create API Key"
4. Copy the key

---

## Running the App (Every Time)

### Step 1: Open Command Prompt
```
Win + R → type "cmd" → press Enter
```

### Step 2: Go to Project Folder
```bash
cd "c:\Users\raksh\OneDrive\Desktop\RAKSHA . PERSONAL\ai planner"
```

### Step 3: Activate Virtual Environment
```bash
venv\Scripts\activate
```

### Step 4: Run the App
```bash
streamlit run app.py
```

### Step 5: Use the App
1. Browser opens automatically to http://localhost:8501
2. Paste your Gemini API key in the sidebar
3. Fill in trip details
4. Click "Generate Itinerary"
5. Enjoy your AI-generated travel plan!

---

## Stopping the App

Press `Ctrl + C` in the command prompt.

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| "python not found" | Install Python from python.org |
| "streamlit not found" | Run: `pip install streamlit` |
| "API key invalid" | Get new key from Google AI Studio |
| App won't load | Check if port 8501 is free |

---

## Quick Commands Reference

```bash
# Navigate to project
cd "c:\Users\raksh\OneDrive\Desktop\RAKSHA . PERSONAL\ai planner"

# Activate environment
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run app
streamlit run app.py

# Stop app
Ctrl + C
```

---

**Need Help?** Check the full README.md for detailed documentation.
