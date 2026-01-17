# StuTrip AI - Student Travel Planner

> **AI-Powered Travel Planning for Budget-Conscious Students**

![Python](https://img.shields.io/badge/Python-3.8+-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red)
![Gemini AI](https://img.shields.io/badge/Google-Gemini%20AI-yellow)

## 🎯 What is StuTrip AI?

StuTrip AI is an intelligent travel planning application specifically designed for college students and budget travelers. It uses Google's Gemini AI to generate personalized, budget-friendly travel itineraries in under 30 seconds.

### ✨ Key Features

- 🤖 **AI-Powered Itineraries** - Generate complete trip plans with a single click
- 💰 **Budget Optimization** - Stay within your budget with smart suggestions
- 🎯 **Personalization** - Customize based on interests, food preferences, and trip type
- 👥 **Group Planning** - Automatic expense splitting for friend groups
- 🗺️ **Maps Integration** - Visual route planning with OpenStreetMap
- 🛡️ **Safety Module** - Emergency contacts and safety tips
- 📄 **PDF Export** - Download your itinerary for offline use
- 💬 **Chat Assistant** - Modify your itinerary with natural language

---

## 📁 Project Structure

```
ai planner/
│
├── 📄 app.py                      # Main Streamlit application
├── 📄 config.py                   # Configuration and constants  
├── 📄 requirements.txt            # Python dependencies
│
├── 📁 components/                 # UI Components
│   ├── __init__.py
│   ├── sidebar.py                 # User input form
│   ├── itinerary.py               # Itinerary display
│   ├── chat.py                    # AI chat assistant
│   ├── maps.py                    # Map visualization
│   ├── transport.py               # Transport comparison
│   └── safety.py                  # Safety & emergency info
│
├── 📁 services/                   # Backend Services
│   ├── __init__.py
│   ├── gemini_service.py          # Gemini AI integration
│   ├── prompt_templates.py        # AI prompts
│   └── pdf_generator.py           # PDF export
│
├── 📁 utils/                      # Utilities
│   ├── __init__.py
│   ├── session_state.py           # State management
│   └── helpers.py                 # Helper functions
│
└── 📁 assets/                     # Static assets
    └── style.css                  # Custom styling
```

---

## 🚀 Quick Start Guide

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Google Gemini API key

### Step 1: Navigate to Project Directory

```bash
cd "c:\Users\raksh\OneDrive\Desktop\RAKSHA . PERSONAL\ai planner"
```

### Step 2: Create Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate on Windows
venv\Scripts\activate

# Activate on Mac/Linux
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Get Your Gemini API Key

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the generated key

### Step 5: Run the Application

```bash
streamlit run app.py
```

### Step 6: Open in Browser

The app will automatically open in your browser at:
```
http://localhost:8501
```

---

## 📖 How to Use

### 1. Enter Your API Key
- In the sidebar, paste your Gemini API key in the "API Configuration" section

### 2. Fill Trip Details
- **City**: Select your starting city (Chennai, Bangalore, Mumbai, etc.)
- **Budget**: Set your total budget (₹2,000 - ₹10,000)
- **Duration**: Choose trip length (1-7 days)
- **Interests**: Select what you love (Food, Nature, History, etc.)
- **Trip Type**: Solo, Friends, Educational, etc.
- **Group Size**: For expense splitting
- **Food Preference**: Veg, Non-Veg, or No Preference

### 3. Generate Itinerary
- Click **"🚀 Generate Itinerary"**
- Wait ~30 seconds for AI to create your plan

### 4. Optimize Your Trip
Use the optimization buttons:
- 🪙 **Cheaper Option** - Find budget alternatives
- 🚶 **Less Walking** - Reduce walking distance
- 🎉 **More Fun** - Add entertainment activities

### 5. Explore Features
- **📋 Itinerary Tab** - View day-by-day plan
- **💬 AI Chat Tab** - Modify with natural language
- **🗺️ Map Tab** - See route visualization
- **🚌 Transport Tab** - Compare travel options
- **🛡️ Safety Tab** - Emergency contacts & tips

### 6. Download PDF
- Click **"📄 Download PDF"** to save your itinerary

---

## 🔧 Configuration Options

### Environment Variables (Optional)

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

### Customization

Edit `config.py` to customize:
- Budget ranges
- Available cities
- Interest categories
- Trip types
- Theme colors

---

## 📊 Features Deep Dive

### AI Itinerary Generation

The app uses sophisticated prompt engineering to generate:
- Day-wise detailed schedules
- Specific timings for activities
- Cost breakdown in INR
- Travel directions between locations
- Student-focused tips and discounts

### Budget Optimization

Three optimization modes:
1. **Cheaper** - Replaces paid attractions with free alternatives
2. **Less Walking** - Groups nearby attractions together
3. **More Fun** - Adds entertainment and social activities

### Chat Modifications

Natural language commands supported:
- "Add shopping near Marina Beach"
- "Remove expensive places"
- "Make it a one-day trip"
- "Add more vegetarian restaurants"

### PDF Export

The generated PDF includes:
- Trip overview and details
- Full itinerary with costs
- Safety information
- Emergency contacts

---

## 🛠️ Technical Details

### Technologies Used

| Component | Technology |
|-----------|------------|
| Frontend | Streamlit 1.28+ |
| AI Engine | Google Gemini 1.5 Flash |
| PDF Generation | FPDF2 |
| Maps | OpenStreetMap Embed |
| Styling | Custom CSS |

### API Usage

- Uses Gemini 1.5 Flash for fast responses
- Temperature settings optimized per use case:
  - Itinerary generation: 0.7
  - Modifications: 0.6
  - Safety info: 0.5

---

## 🐛 Troubleshooting

### Common Issues

**1. "API key is required" error**
- Make sure you've entered your Gemini API key in the sidebar
- Check that the key is valid at Google AI Studio

**2. "Failed to generate content" error**
- Check your internet connection
- Verify API key hasn't expired
- Try refreshing the page

**3. Slow generation**
- First request may take longer
- Typical generation time: 15-30 seconds

**4. PDF download not working**
- Clear browser cache
- Try a different browser
- Check console for errors

---

## 📞 Emergency Contacts (India)

| Service | Number |
|---------|--------|
| Police | 100 |
| Ambulance | 102 |
| Fire | 101 |
| Women Helpline | 1091 |
| Tourist Helpline | 1363 |
| Universal Emergency | 112 |

---

## 🤝 Contributing

Feel free to:
- Report bugs
- Suggest features
- Submit pull requests

---

## 📄 License

This project is created for educational purposes.

---

## 👨‍💻 Demo Scenario

**Perfect for Hackathon Demo (Under 2 minutes):**

1. **30s** - Enter trip details (Chennai, 2 days, ₹5000, History + Food)
2. **30s** - Generate itinerary with AI
3. **30s** - Use "Cheaper Option" to optimize budget
4. **30s** - Show map, download PDF

---

<div align="center">

**Made with ❤️ for Budget-Conscious Students**

*Powered by Google Gemini AI*

</div>
