# Session State Management for StuTrip AI
import streamlit as st
from datetime import datetime, timedelta


from utils.auth import init_auth

def initialize_session_state():
    """Initialize all session state variables"""
    
    # Initialize auth system
    init_auth()
    
    # Auth state
    if 'is_logged_in' not in st.session_state:
        st.session_state.is_logged_in = False
    
    if 'username' not in st.session_state:
        st.session_state.username = None
        
    if 'user_data' not in st.session_state:
        st.session_state.user_data = None
    
    # User inputs
    if 'user_inputs' not in st.session_state:
        st.session_state.user_inputs = {
            'budget': 5000,
            'days': 2,
            'city': 'Chennai',
            'interests': [],
            'trip_type': 'Friends Getaway',
            'start_date': datetime.now().date(),
            'food_pref': 'No Preference',
            'group_size': 1
        }
    
    # Generated itinerary
    if 'itinerary' not in st.session_state:
        st.session_state.itinerary = None
    
    # Raw itinerary text for modifications
    if 'itinerary_text' not in st.session_state:
        st.session_state.itinerary_text = ""
    
    # Chat history
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []
    
    # Safety information
    if 'safety_info' not in st.session_state:
        st.session_state.safety_info = None
    
    # Transport comparison
    if 'transport_info' not in st.session_state:
        st.session_state.transport_info = None
    
    # Loading states
    if 'is_generating' not in st.session_state:
        st.session_state.is_generating = False
    
    # API key
    if 'api_key' not in st.session_state:
        st.session_state.api_key = ""
    
    # Current optimization mode
    if 'optimization_mode' not in st.session_state:
        st.session_state.optimization_mode = None


def update_user_inputs(**kwargs):
    """Update user inputs in session state"""
    for key, value in kwargs.items():
        if key in st.session_state.user_inputs:
            st.session_state.user_inputs[key] = value


def get_user_inputs():
    """Get current user inputs"""
    return st.session_state.user_inputs


def set_itinerary(itinerary_text):
    """Store generated itinerary"""
    st.session_state.itinerary_text = itinerary_text
    st.session_state.itinerary = itinerary_text


def get_itinerary():
    """Get current itinerary"""
    return st.session_state.itinerary_text


def add_chat_message(role, content):
    """Add a message to chat history"""
    st.session_state.chat_history.append({
        'role': role,
        'content': content,
        'timestamp': datetime.now()
    })


def get_chat_history():
    """Get chat history"""
    return st.session_state.chat_history


def clear_chat_history():
    """Clear chat history"""
    st.session_state.chat_history = []


def set_safety_info(info):
    """Store safety information"""
    st.session_state.safety_info = info


def get_safety_info():
    """Get safety information"""
    return st.session_state.safety_info


def set_transport_info(info):
    """Store transport comparison info"""
    st.session_state.transport_info = info


def get_transport_info():
    """Get transport comparison info"""
    return st.session_state.transport_info


def calculate_per_person_cost(total_cost, group_size):
    """Calculate per person cost for group trips"""
    if group_size <= 0:
        return total_cost
    return round(total_cost / group_size, 2)
