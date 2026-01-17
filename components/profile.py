# User Profile Component
import streamlit as st
import json
from components.itinerary import render_itinerary, render_budget_summary

def render_profile():
    """Render user profile page"""
    
    st.markdown("## 👤 My Profile")
    
    # User stats
    user_data = st.session_state.user_data
    saved_trips = user_data.get('saved_trips', [])
    
    col1, col2 = st.columns([1, 3])
    
    with col1:
        st.markdown(f"""
        <div style='background: rgba(30, 41, 59, 0.7); padding: 2rem; border-radius: 16px; text-align: center; border: 1px solid rgba(99, 102, 241, 0.2);'>
            <div style='width: 80px; height: 80px; background: #6366f1; border-radius: 50%; display: flex; align-items: center; justify-content: center; color: white; font-size: 2rem; margin: 0 auto 1rem auto;'>
                {st.session_state.username[0].upper()}
            </div>
            <h3 style='margin: 0; color: #f8fafc;'>{st.session_state.username}</h3>
            <p style='color: #94a3b8; margin-top: 0.5rem;'>Joined: {user_data.get('joined_at', 'Recently')[:10]}</p>
            <div style='margin-top: 1.5rem; padding: 1rem; background: rgba(99, 102, 241, 0.1); border-radius: 12px;'>
                <div style='font-size: 1.5rem; font-weight: bold; color: #818cf8;'>{len(saved_trips)}</div>
                <div style='font-size: 0.8rem; color: #cbd5e1;'>Saved Trips</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("### ✈️ Saved Itineraries")
        
        if not saved_trips:
            st.info("You haven't saved any trips yet. Generate an itinerary to save it!")
        else:
            for i, trip in enumerate(reversed(saved_trips)):
                with st.expander(f"📍 {trip.get('city', 'Trip')} - {trip.get('days')} Days ({trip.get('date_saved', '')})"):
                    st.markdown(f"**Budget:** ₹{trip.get('budget', 0)}")
                    render_itinerary(trip.get('itinerary_text', ''))
                    
                    if st.button("Load this trip", key=f"load_{i}"):
                        from utils.session_state import set_itinerary, update_user_inputs
                        set_itinerary(trip.get('itinerary_text', ''))
                        update_user_inputs(**{
                            'city': trip.get('city'),
                            'budget': trip.get('budget'),
                            'days': trip.get('days')
                        })
                        st.success("Trip loaded! Go to the 'Plan' tab to view it.")
                        st.rerun()
