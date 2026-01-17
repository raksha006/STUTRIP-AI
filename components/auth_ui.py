# Authentication UI Components
import streamlit as st
from utils.auth import login, signup

def render_login_signup():
    """Render Login/Signup forms"""
    
    st.markdown("""
    <style>
    .auth-container {
        max-width: 400px;
        margin: 0 auto;
        padding: 2rem;
        background: rgba(30, 41, 59, 0.7);
        backdrop-filter: blur(10px);
        border-radius: 16px;
        border: 1px solid rgba(99, 102, 241, 0.2);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
    }
    </style>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        tab1, tab2 = st.tabs(["🔒 Login", "📝 Sign Up"])
        
        with tab1:
            with st.form("login_form"):
                username = st.text_input("Username")
                password = st.text_input("Password", type="password")
                
                submitted = st.form_submit_button("Log In", use_container_width=True)
                
                if submitted:
                    if not username or not password:
                        st.error("Please enter both username and password")
                    else:
                        success, msg = login(username, password)
                        if success:
                            st.success(msg)
                            st.rerun()
                        else:
                            st.error(msg)
        
        with tab2:
            with st.form("signup_form"):
                new_user = st.text_input("Choose Username")
                new_pass = st.text_input("Choose Password", type="password")
                email = st.text_input("Email (Optional)")
                
                submitted = st.form_submit_button("Create Account", use_container_width=True)
                
                if submitted:
                    if not new_user or not new_pass:
                        st.error("Username and password are required")
                    else:
                        success, msg = signup(new_user, new_pass, email)
                        if success:
                            st.success(msg)
                        else:
                            st.error(msg)

def render_user_profile_header():
    """Render user profile summary in sidebar"""
    if st.session_state.get('is_logged_in'):
        st.markdown(f"""
        <div style='background: rgba(99, 102, 241, 0.1); padding: 1rem; border-radius: 12px; margin-bottom: 1rem; border: 1px solid rgba(99, 102, 241, 0.2);'>
            <div style='display: flex; align-items: center; gap: 0.5rem;'>
                <div style='width: 32px; height: 32px; background: #6366f1; border-radius: 50%; display: flex; align-items: center; justify-content: center; color: white; font-weight: bold;'>
                    {st.session_state.username[0].upper()}
                </div>
                <div>
                    <div style='font-weight: 600; color: #f8fafc;'>{st.session_state.username}</div>
                    <div style='font-size: 0.8rem; color: #94a3b8;'>Travelner</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("🚪 Log Out", use_container_width=True):
            from utils.auth import logout
            logout()
    else:
        st.info("👋 Plan your trips better! Sign in to save itineraries.")
