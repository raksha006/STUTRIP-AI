# Sidebar Component for User Input Collection
import streamlit as st
from datetime import datetime, timedelta
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import (
    MIN_BUDGET, MAX_BUDGET, DEFAULT_BUDGET,
    MIN_DAYS, MAX_DAYS, DEFAULT_DAYS,
    MIN_DAYS, MAX_DAYS, DEFAULT_DAYS,
    INTERESTS, TRIP_TYPES, FOOD_PREFERENCES, CITIES, HOTEL_PREFERENCES
)
from utils.session_state import update_user_inputs, get_user_inputs
from utils.helpers import format_currency, get_budget_category
from components.auth_ui import render_user_profile_header


def render_sidebar():
    """Render the sidebar with all user inputs"""
    
    with st.sidebar:
        # App branding
        st.markdown("""
        <div style='text-align: center; padding: 1rem 0;'>
            <h1 style='color: #6366f1; margin: 0;'>🎒 StuTrip AI</h1>
            <p style='color: #94a3b8; font-size: 0.9rem;'>Student Travel Planner</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.divider()
        
        # Auth Header
        render_user_profile_header()
        
        st.divider()
        
        # Trip Planning Form
        st.markdown("### ✈️ Plan Your Trip")
        
        # Trip Planning Container (No form for live updates)
        st.markdown("### ✈️ Plan Your Trip")
        
        # City selection
        city = st.selectbox(
            "📍 Starting City",
            options=CITIES,
            index=CITIES.index("Chennai"),
            help="Select your departure city"
        )
        
        # Custom Budget Steps (Non-linear)
        budget_steps = [500, 650, 750, 850, 1000, 1250, 1500, 1750, 2000, 2500, 3000, 4000, 5000, 7500, 10000, 15000, 20000, 25000, 35000, 50000, 75000, 100000, 150000, 200000, 300000, 500000, 750000, 1000000, 1500000, 2000000]
        
        budget = st.select_slider(
            "💸 Total Investment (₹)",
            options=budget_steps,
            value=DEFAULT_BUDGET if DEFAULT_BUDGET in budget_steps else 5000,
            help="Your total investment for this itinerary"
        )
        
        # Show budget strategy
        budget_category = get_budget_category(budget)
        st.markdown(f"<p style='color: #6366f1; font-size: 0.8rem; margin-top: -10px; margin-bottom: 20px;'>Strategy: {budget_category}</p>", unsafe_allow_html=True)
        
        st.divider()
        
        # Trip duration & Dates
        st.markdown("**📅 Schedule & Timeline**")
        
        start_date = st.date_input(
            "🗓️ Commencement",
            value=datetime.now().date() + timedelta(days=7),
            min_value=datetime.now().date(),
            help="Scheduled start date"
        )
        
        # Set dynamic default for end date
        default_end = start_date + timedelta(days=DEFAULT_DAYS-1)
        end_date = st.date_input(
            "🗓️ Conclusion",
            value=default_end,
            min_value=start_date,
            help="Scheduled end date"
        )
        
        # Calculate days from dates
        delta = end_date - start_date
        days = max(1, delta.days + 1)
        
        # Validation for max days
        if days > MAX_DAYS:
            st.error(f"Plan exceeds Maximum limit of {MAX_DAYS} days.")
            days_display_color = "#ef4444"
        else:
            days_display_color = "#10b981"
            
        st.markdown(f"""
        <div style='background: rgba(255, 255, 255, 0.05); padding: 10px; border-radius: 8px; border: 1px solid rgba(255, 255, 255, 0.1); margin: 10px 0;'>
            <p style='color: #94a3b8; font-size: 0.8rem; margin: 0;'>Calculated Allocation</p>
            <p style='color: {days_display_color}; font-size: 1.1rem; font-weight: 600; margin: 0;'>{days} Days</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.divider()
        
        # Interests (multi-select)
        st.markdown("**🎯 Preferences & Interests**")
        interests = []
        # Group interests in a more compact grid
        for i in range(0, len(INTERESTS), 2):
            cols = st.columns(2)
            with cols[0]:
                if st.checkbox(INTERESTS[i], key=f"int_{i}"):
                    interests.append(INTERESTS[i])
            if i + 1 < len(INTERESTS):
                with cols[1]:
                    if st.checkbox(INTERESTS[i+1], key=f"int_{i+1}"):
                        interests.append(INTERESTS[i+1])
        
        st.divider()
        
        # Trip type
        trip_type = st.selectbox(
            "💼 Travel Scope",
            options=TRIP_TYPES,
            index=1,
            help="Scope of your travel"
        )
        
        # Group size (shown for group trips)
        group_size = 1
        if trip_type in ["Friends Getaway", "Family Visit", "Educational Trip"]:
            group_size = st.number_input(
                "👫 Delegates/People",
                min_value=1,
                max_value=20,
                value=4,
                help="Number of people included"
            )
        
        # Food preference
        food_pref = st.selectbox(
            "🍽️ Culinary Preference",
            options=FOOD_PREFERENCES,
            index=0,
            help="Your dietary requirement"
        )
        
        # Hotel Preference
        hotel_pref = st.selectbox(
            "🏨 Accommodation Tier",
            options=HOTEL_PREFERENCES,
            index=3,
            help="Preferred accommodation standard"
        )
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Submit button
        submitted = st.button(
            "🚀 Generate Professional Itinerary",
            use_container_width=True,
            type="primary"
        )
        
        if submitted:
            if not st.session_state.get('is_logged_in'):
                st.warning("Please Login to Generate Itineraries")
                return None
            
            if days > MAX_DAYS:
                st.error(f"Cannot generate plan for more than {MAX_DAYS} days.")
                return None
                
            # Validate inputs
            if not interests:
                st.error("Please select at least one interest!")
                return None
            
            # Update session state and return
            user_inputs = {
                'city': city,
                'budget': budget,
                'days': days,
                'start_date': start_date,
                'end_date': end_date,
                'interests': interests,
                'trip_type': trip_type,
                'group_size': group_size,
                'food_pref': food_pref,
                'hotel_pref': hotel_pref
            }
            
            for key, value in user_inputs.items():
                update_user_inputs(**{key: value})
            
            return user_inputs
        
        # Quick stats
        st.divider()
        st.markdown("### 📊 Quick Stats")
        current_inputs = get_user_inputs()
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Daily Budget", format_currency(current_inputs['budget'] / max(current_inputs['days'], 1)))
        with col2:
            if current_inputs['group_size'] > 1:
                st.metric("Per Person", format_currency(current_inputs['budget'] / current_inputs['group_size']))
        
        # Help section
        st.divider()
        with st.expander("ℹ️ How to use"):
            st.markdown("""
            1. **Select your city** and set your budget
            2. **Choose your interests** - select what you love!
            3. **Click Generate** to create your itinerary
            4. **Refine with AI** using the optimization buttons
            5. **Download as PDF** when ready
            """)
        
        return None


def render_api_key_warning():
    """Show warning if API key is not set"""
    if not st.session_state.get('api_key'):
        st.warning("⚠️ Please enter your Gemini API key in the sidebar to generate itineraries.")
        st.markdown("""
        **How to get an API key:**
        1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
        2. Sign in with your Google account
        3. Create a new API key
        4. Copy and paste it in the sidebar
        """)
        return False
    return True
