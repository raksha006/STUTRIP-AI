# Itinerary Display Component
import streamlit as st


def render_itinerary(itinerary_text):
    """Render the generated itinerary with nice formatting"""
    
    if not itinerary_text:
        render_empty_state()
        return
    
    # Main itinerary container
    st.markdown("""
    <style>
    .itinerary-container {
        background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
        border-radius: 16px;
        padding: 2rem;
        margin: 1rem 0;
    }
    .day-card {
        background: #334155;
        border-radius: 12px;
        padding: 1.5rem;
        margin: 1rem 0;
        border-left: 4px solid #6366f1;
    }
    .cost-badge {
        background: #10b981;
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.875rem;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Display itinerary
    st.markdown(itinerary_text)


def render_empty_state():
    """Render empty state when no itinerary is generated"""
    st.markdown("""
    <div style='text-align: center; padding: 4rem 2rem; background: linear-gradient(135deg, rgba(30, 41, 59, 0.9) 0%, rgba(15, 23, 42, 0.95) 100%); backdrop-filter: blur(20px); border-radius: 24px; margin: 2rem 0; border: 1px solid rgba(99, 102, 241, 0.2); box-shadow: 0 20px 60px rgba(0, 0, 0, 0.4);'>
        <div style='font-size: 5rem; margin-bottom: 1rem; filter: drop-shadow(0 0 20px rgba(99, 102, 241, 0.5));'>🗺️</div>
        <h2 style='color: #f8fafc; margin: 1rem 0; font-size: 2rem; font-weight: 700; background: linear-gradient(135deg, #6366f1, #a855f7, #ec4899); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;'>Ready to Plan Your Adventure?</h2>
        <p style='color: #94a3b8; font-size: 1.15rem; line-height: 1.7; max-width: 500px; margin: 0 auto;'>
            Fill in your trip details in the sidebar and click<br>
            <strong style='color: #818cf8;'>"Generate Itinerary"</strong> to get started!
        </p>
        <div style='display: flex; justify-content: center; gap: 1rem; margin-top: 2.5rem; flex-wrap: wrap;'>
            <div style='background: rgba(99, 102, 241, 0.15); border: 1px solid rgba(99, 102, 241, 0.3); padding: 0.75rem 1.5rem; border-radius: 50px; display: flex; align-items: center; gap: 0.5rem;'>
                <span style='font-size: 1.25rem;'>✨</span>
                <span style='color: #a5b4fc; font-size: 0.9rem; font-weight: 500;'>AI-Powered</span>
            </div>
            <div style='background: rgba(16, 185, 129, 0.15); border: 1px solid rgba(16, 185, 129, 0.3); padding: 0.75rem 1.5rem; border-radius: 50px; display: flex; align-items: center; gap: 0.5rem;'>
                <span style='font-size: 1.25rem;'>💰</span>
                <span style='color: #6ee7b7; font-size: 0.9rem; font-weight: 500;'>Budget-Friendly</span>
            </div>
            <div style='background: rgba(168, 85, 247, 0.15); border: 1px solid rgba(168, 85, 247, 0.3); padding: 0.75rem 1.5rem; border-radius: 50px; display: flex; align-items: center; gap: 0.5rem;'>
                <span style='font-size: 1.25rem;'>🎓</span>
                <span style='color: #c4b5fd; font-size: 0.9rem; font-weight: 500;'>Student-Focused</span>
            </div>
        </div>
        <div style='margin-top: 3rem; padding: 1.5rem 2rem; background: rgba(99, 102, 241, 0.1); border-radius: 16px; display: inline-block; border: 1px solid rgba(99, 102, 241, 0.2);'>
            <p style='color: #94a3b8; margin: 0; font-size: 0.95rem;'>
                👈 <strong style='color: #818cf8;'>Start here:</strong> Use the sidebar to enter your trip details
            </p>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_optimization_buttons():
    """Render budget optimization buttons"""
    
    st.markdown("### 🎛️ Optimize Your Trip")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        cheaper = st.button(
            "🪙 Cheaper Option",
            use_container_width=True,
            help="Find more budget-friendly alternatives"
        )
    
    with col2:
        less_walking = st.button(
            "🚶 Less Walking",
            use_container_width=True,
            help="Reduce walking distance between places"
        )
    
    with col3:
        more_fun = st.button(
            "🎉 More Fun",
            use_container_width=True,
            help="Add more entertainment and activities"
        )
    
    return {
        'cheaper': cheaper,
        'less_walking': less_walking,
        'more_fun': more_fun
    }


def render_student_tips():
    """Render student-focused tips section"""
    
    with st.expander("🎓 Student Tips & Discounts", expanded=False):
        st.markdown("""
        ### 💡 Money-Saving Tips for Students
        
        **🎫 Student Discounts:**
        - Carry your college ID for discounts at museums and attractions
        - ISIC card holders get up to 50% off at many places
        - Ask for student rates at hostels and cafes
        
        **🏨 Accommodation Hacks:**
        - Book hostels with dorm beds (₹200-500/night)
        - Look for hostels with free breakfast
        - Consider homestays for authentic experiences
        
        **🍜 Food Savings:**
        - Eat at local dhabas and street food stalls
        - Look for "meals" (thali) for best value
        - Carry a water bottle to refill
        
        **🚌 Transport Tips:**
        - Use public buses and metro
        - Walk for short distances (< 1km)
        - Share autos with fellow travelers
        
        **📱 Useful Apps:**
        - Google Maps - Navigation & public transport
        - Zomato/Swiggy - Find budget eats
        - Hostelworld - Budget accommodation
        - RedBus - Bus booking
        """)


def render_budget_summary(itinerary_text, user_inputs):
    """Render a professional quick status summary card"""
    
    budget = user_inputs.get('budget', 5000)
    days = user_inputs.get('days', 2)
    group_size = user_inputs.get('group_size', 1)
    per_day = budget / days
    per_head = budget / group_size
    
    st.markdown(f"""
    <div style='background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%); padding: 1.5rem; border-radius: 16px; border: 1px solid rgba(99, 102, 241, 0.2); margin-bottom: 2rem;'>
        <h4 style='color: #818cf8; margin-bottom: 1rem; font-size: 0.9rem; text-transform: uppercase; letter-spacing: 0.05em;'>📋 Professional Quick Status</h4>
        <div style='display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 1rem;'>
            <div style='background: rgba(255, 255, 255, 0.03); padding: 1rem; border-radius: 12px; border: 1px solid rgba(255, 255, 255, 0.05);'>
                <p style='color: #94a3b8; font-size: 0.8rem; margin: 0;'>Total Investment</p>
                <p style='color: #f8fafc; font-size: 1.25rem; font-weight: 600; margin: 0;'>₹{budget:,}</p>
            </div>
            <div style='background: rgba(255, 255, 255, 0.03); padding: 1rem; border-radius: 12px; border: 1px solid rgba(255, 255, 255, 0.05);'>
                <p style='color: #94a3b8; font-size: 0.8rem; margin: 0;'>Cost Per Head</p>
                <p style='color: #10b981; font-size: 1.25rem; font-weight: 600; margin: 0;'>₹{per_head:,.0f}</p>
            </div>
            <div style='background: rgba(255, 255, 255, 0.03); padding: 1rem; border-radius: 12px; border: 1px solid rgba(255, 255, 255, 0.05);'>
                <p style='color: #94a3b8; font-size: 0.8rem; margin: 0;'>Daily Allocation</p>
                <p style='color: #f8fafc; font-size: 1.25rem; font-weight: 600; margin: 0;'>₹{per_day:,.0f}</p>
            </div>
            <div style='background: rgba(255, 255, 255, 0.03); padding: 1rem; border-radius: 12px; border: 1px solid rgba(255, 255, 255, 0.05);'>
                <p style='color: #94a3b8; font-size: 0.8rem; margin: 0;'>Plan Duration</p>
                <p style='color: #f8fafc; font-size: 1.25rem; font-weight: 600; margin: 0;'>{days} Days</p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_loading_state():
    """Render loading animation while generating"""
    
    st.markdown("""
    <div style='text-align: center; padding: 4rem 2rem;'>
        <div class='loading-spinner'></div>
        <h3 style='color: #6366f1; margin-top: 2rem;'>✨ Creating Your Perfect Itinerary...</h3>
        <p style='color: #94a3b8;'>Our AI is finding the best budget-friendly options for you</p>
    </div>
    """, unsafe_allow_html=True)
    
    with st.spinner("Generating your personalized itinerary..."):
        return True
