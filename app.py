# StuTrip AI - Student Travel Planner
# Main Application Entry Point

import streamlit as st
import os
import sys
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import components
from components.sidebar import render_sidebar
from components.itinerary import (
    render_itinerary, 
    render_empty_state, 
    render_optimization_buttons,
    render_student_tips,
    render_budget_summary
)
from components.chat import render_chat_interface, add_to_chat, render_quick_actions
from components.maps import render_map, render_route_list
from components.transport import render_transport_comparison, render_transport_apps
from components.safety import render_safety_module, render_sos_button
from components.auth_ui import render_login_signup
from components.profile import render_profile
from utils.auth import save_trip_to_profile

# Import services
from services.gemini_service import get_gemini_service, validate_api_key
from services.prompt_templates import (
    get_itinerary_prompt,
    get_cheaper_option_prompt,
    get_less_walking_prompt,
    get_more_fun_prompt,
    get_chat_modification_prompt,
    get_safety_prompt,
    get_transport_prompt
)
from services.pdf_generator import get_pdf_download

# Import utilities
from utils.session_state import (
    initialize_session_state,
    get_user_inputs,
    set_itinerary,
    get_itinerary,
    get_safety_info,
    set_safety_info
)
from utils.helpers import format_currency, validate_inputs


# Page configuration
st.set_page_config(
    page_title="StuTrip AI - Student Travel Planner",
    page_icon="🎒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load custom CSS
def load_css():
    css_path = os.path.join(os.path.dirname(__file__), "assets", "style.css")
    if os.path.exists(css_path):
        with open(css_path) as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

# Initialize session state
initialize_session_state()

# Load API key from environment
if 'api_key' not in st.session_state or not st.session_state.api_key:
    st.session_state.api_key = os.getenv('GEMINI_API_KEY', '')


def generate_itinerary(user_inputs):
    """Generate itinerary using Gemini API"""
    try:
        service = get_gemini_service(st.session_state.get('api_key'))
        service.initialize()

        prompt = get_itinerary_prompt(
            city=user_inputs['city'],
            days=user_inputs['days'],
            budget=user_inputs['budget'],
            interests=user_inputs['interests'],
            trip_type=user_inputs['trip_type'],
            food_pref=user_inputs['food_pref'],
            group_size=user_inputs['group_size'],
            start_date=user_inputs.get('start_date'),
            end_date=user_inputs.get('end_date'),
            hotel_pref=user_inputs.get('hotel_pref')
        )

        print(f"DEBUG: Generating {user_inputs['days']} day itinerary for {user_inputs['city']}")
        itinerary = service.generate_itinerary(prompt)
        return itinerary, None
    except Exception as e:
        return None, str(e)


def regenerate_with_optimization(optimization_type):
    """Regenerate itinerary with optimization"""
    current_itinerary = get_itinerary()
    if not current_itinerary:
        st.warning("Please generate an itinerary first!")
        return
    
    user_inputs = get_user_inputs()
    
    try:
        service = get_gemini_service(st.session_state.get('api_key'))
        service.initialize()
        
        if optimization_type == 'cheaper':
            prompt = get_cheaper_option_prompt(current_itinerary, user_inputs['budget'], user_inputs['days'])
        elif optimization_type == 'less_walking':
            prompt = get_less_walking_prompt(current_itinerary, user_inputs['days'])
        elif optimization_type == 'more_fun':
            prompt = get_more_fun_prompt(current_itinerary, user_inputs['interests'], user_inputs['days'])
        else:
            return
        
        with st.spinner(f"Optimizing for {optimization_type.replace('_', ' ')}..."):
            new_itinerary = service.modify_itinerary(prompt)
            set_itinerary(new_itinerary)
            st.success(f"✅ Itinerary optimized for {optimization_type.replace('_', ' ')}!")
            st.rerun()
    except Exception as e:
        st.error(f"Error optimizing itinerary: {str(e)}")


def handle_chat_message(message):
    """Handle chat message for itinerary modification"""
    current_itinerary = get_itinerary()
    if not current_itinerary:
        add_to_chat('assistant', "Please generate an itinerary first, then I can help you modify it!")
        return
    
    user_inputs = get_user_inputs()
    add_to_chat('user', message)
    
    try:
        service = get_gemini_service(st.session_state.get('api_key'))
        service.initialize()
        
        prompt = get_chat_modification_prompt(current_itinerary, message, user_inputs)
        
        with st.spinner("Updating your itinerary..."):
            response = service.chat_response(prompt)
            set_itinerary(response)
            add_to_chat('assistant', "I've updated your itinerary based on your request! Check the new version above.")
            st.rerun()
    except Exception as e:
        add_to_chat('assistant', f"Sorry, I couldn't update the itinerary: {str(e)}")


def main():
    """Main application function"""
    
    # Header with premium styling
    st.markdown("""
    <div style='text-align: center; padding: 2rem 0 3rem 0; position: relative;'>
        <div style='position: absolute; top: 0; left: 50%; transform: translateX(-50%); width: 200px; height: 200px; background: radial-gradient(circle, rgba(99, 102, 241, 0.3) 0%, transparent 70%); filter: blur(40px); z-index: -1;'></div>
        <h1 style='font-size: 3rem; margin: 0; background: linear-gradient(135deg, #6366f1 0%, #a855f7 50%, #ec4899 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; font-weight: 700;'>🎒 StuTrip AI</h1>
        <p style='color: #94a3b8; font-size: 1.2rem; margin-top: 0.75rem; letter-spacing: 0.5px;'>
            AI-Powered Student Travel Planner
        </p>
        <div style='display: flex; justify-content: center; gap: 1rem; margin-top: 1rem;'>
            <span style='background: rgba(99, 102, 241, 0.2); border: 1px solid rgba(99, 102, 241, 0.3); padding: 0.4rem 1rem; border-radius: 20px; font-size: 0.85rem; color: #a5b4fc;'>✨ AI-Powered</span>
            <span style='background: rgba(16, 185, 129, 0.2); border: 1px solid rgba(16, 185, 129, 0.3); padding: 0.4rem 1rem; border-radius: 20px; font-size: 0.85rem; color: #6ee7b7;'>💰 Budget-Friendly</span>
            <span style='background: rgba(168, 85, 247, 0.2); border: 1px solid rgba(168, 85, 247, 0.3); padding: 0.4rem 1rem; border-radius: 20px; font-size: 0.85rem; color: #c4b5fd;'>🛡️ Safe & Smart</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar - User inputs
    submitted_inputs = render_sidebar()
    
    # Handle form submission
    if submitted_inputs:
        with st.spinner("🚀 Generating your perfect itinerary..."):
            itinerary, error = generate_itinerary(submitted_inputs)
            
            if error:
                st.error(f"❌ Error generating itinerary: {error}")
            else:
                set_itinerary(itinerary)
                # Auto-save to profile
                save_trip_to_profile({
                    'city': submitted_inputs['city'],
                    'budget': submitted_inputs['budget'],
                    'days': submitted_inputs['days'],
                    'itinerary_text': itinerary,
                    'date_saved': str(datetime.now().date())
                })
                st.success("✅ Your itinerary is ready and saved to your profile!")
                st.rerun()
    
    # Check login status
    if not st.session_state.get('is_logged_in'):
        st.info("👋 Welcome to StuTrip AI! Please log in to plan your trips.")
        render_login_signup()
        return

    # Main content area
    current_itinerary = get_itinerary()
    user_inputs = get_user_inputs()
    
    if current_itinerary:
        # Budget summary
        render_budget_summary(current_itinerary, user_inputs)
        
        st.divider()
        
        # Optimization buttons
        opt_actions = render_optimization_buttons()
        
        if opt_actions['cheaper']:
            regenerate_with_optimization('cheaper')
        elif opt_actions['less_walking']:
            regenerate_with_optimization('less_walking')
        elif opt_actions['more_fun']:
            regenerate_with_optimization('more_fun')
        
        st.divider()
        
        # Main tabs
        tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
            "📋 Itinerary", 
            "💬 AI Chat", 
            "🗺️ Map", 
            "🚌 Transport", 
            "🛡️ Safety",
            "👤 Profile"
        ])
        
        with tab6:
            render_profile()
        
        with tab1:
            render_itinerary(current_itinerary)
            render_student_tips()
            
            # PDF Download
            st.divider()
            st.markdown("### 📥 Download Your Itinerary")
            
            col1, col2 = st.columns([1, 3])
            with col1:
                pdf_bytes, pdf_error = get_pdf_download(
                    current_itinerary, 
                    user_inputs,
                    get_safety_info()
                )
                
                if pdf_bytes:
                    st.download_button(
                        label="📄 Download PDF",
                        data=pdf_bytes,
                        file_name=f"StuTrip_{user_inputs['city']}_{user_inputs['days']}days.pdf",
                        mime="application/pdf",
                        use_container_width=True
                    )
                else:
                    st.error(f"PDF Error: {pdf_error}")
        
        with tab2:
            st.markdown("### 💬 Modify Your Itinerary with AI")
            
            # Quick actions
            quick_action = render_quick_actions()
            if quick_action:
                handle_chat_message(quick_action)
            
            st.divider()
            
            # Chat interface
            chat_input = render_chat_interface()
            if chat_input:
                handle_chat_message(chat_input)
        
        with tab3:
            render_map(user_inputs['city'])
            st.divider()
            render_route_list(current_itinerary, user_inputs['city'])
        
        with tab4:
            render_transport_comparison()
            render_transport_apps()
        
        with tab5:
            render_sos_button()
            render_safety_module(get_safety_info(), user_inputs['city'])
    
    else:
        # Empty state - show instructions
        render_empty_state()
    
    # Footer with premium styling
    st.markdown("""
    <div style='text-align: center; padding: 3rem 0 1.5rem 0; margin-top: 2rem; border-top: 1px solid rgba(99, 102, 241, 0.2);'>
        <p style='color: #64748b; font-size: 1rem; margin: 0;'>Made with ❤️ for Budget-Conscious Students</p>
        <p style='color: #475569; font-size: 0.8rem; margin-top: 0.5rem;'>Powered by Google Gemini AI • © 2026 StuTrip AI</p>
        <div style='margin-top: 1rem;'>
            <span style='color: #6366f1; font-size: 0.75rem;'>🚀 Plan Smart • Travel More • Spend Less</span>
        </div>
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
