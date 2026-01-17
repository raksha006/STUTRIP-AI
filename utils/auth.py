# Simple Authentication Utility
import json
import os
import hashlib
from datetime import datetime
import streamlit as st

# File to store user data (mock database)
USERS_FILE = "users.json"


def init_auth():
    """Initialize authentication system"""
    if not os.path.exists(USERS_FILE):
        with open(USERS_FILE, 'w') as f:
            json.dump({}, f)


def _hash_password(password):
    """Hash password for storage"""
    return hashlib.sha256(password.encode()).hexdigest()


def _load_users():
    """Load users from file"""
    try:
        with open(USERS_FILE, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}


def _save_users(users):
    """Save users to file"""
    with open(USERS_FILE, 'w') as f:
        json.dump(users, f, indent=4)


def signup(username, password, email=""):
    """Register a new user"""
    users = _load_users()
    
    if username in users:
        return False, "Username already exists"
    
    users[username] = {
        "password": _hash_password(password),
        "email": email,
        "joined_at": str(datetime.now()),
        "saved_trips": []
    }
    
    _save_users(users)
    return True, "Account created successfully! Please log in."


def login(username, password):
    """Authenticate user"""
    users = _load_users()
    
    if username not in users:
        return False, "User not found"
    
    if users[username]["password"] == _hash_password(password):
        # Set session state
        st.session_state.is_logged_in = True
        st.session_state.username = username
        st.session_state.user_data = users[username]
        return True, "Logged in successfully!"
    
    return False, "Incorrect password"


def logout():
    """Log out user"""
    st.session_state.is_logged_in = False
    st.session_state.username = None
    st.session_state.user_data = None
    # Rerun to update UI
    st.rerun()


def save_trip_to_profile(trip_data):
    """Save a trip to user profile"""
    if not st.session_state.get('is_logged_in'):
        return False, "Please log in to save trips"
    
    username = st.session_state.username
    users = _load_users()
    
    if username in users:
        if 'saved_trips' not in users[username]:
            users[username]['saved_trips'] = []
            
        users[username]['saved_trips'].append(trip_data)
        _save_users(users)
        
        # Update local session
        st.session_state.user_data = users[username]
        return True, "Trip saved to profile!"
    
    return False, "User not found"
