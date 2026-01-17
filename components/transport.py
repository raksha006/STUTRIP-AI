# Transportation Comparison Component
import streamlit as st


def render_transport_comparison(transport_info=None):
    """Render transportation comparison section"""
    
    st.markdown("### 🚌 Transportation Options")
    
    if transport_info:
        st.markdown(transport_info)
    else:
        render_default_transport_guide()


def render_default_transport_guide():
    """Render default transport guide"""
    
    # Transport mode comparison
    st.markdown("#### Compare Transport Modes")
    
    transport_data = {
        'Mode': ['🚌 Bus', '🚇 Metro', '🛺 Auto', '🚕 Cab', '🚶 Walk'],
        'Cost': ['₹5-30', '₹10-60', '₹50-150', '₹100-300', 'Free'],
        'Speed': ['Slow', 'Fast', 'Medium', 'Fast', 'Slow'],
        'Comfort': ['⭐⭐', '⭐⭐⭐⭐', '⭐⭐⭐', '⭐⭐⭐⭐⭐', '⭐⭐'],
        'Best For': ['Long routes', 'City travel', 'Short trips', 'Groups', '<1km']
    }
    
    st.table(transport_data)
    
    # Tips tabs
    tab1, tab2, tab3 = st.tabs(["🚇 Metro Guide", "🚌 Bus Tips", "🛺 Auto Hacks"])
    
    with tab1:
        st.markdown("""
        **Metro Travel Tips:**
        - Buy a rechargeable metro card for discounts
        - Avoid peak hours (8-10 AM, 5-8 PM)
        - First and last coaches are less crowded
        - Keep change ready for tickets
        - Women's coach available in most metros
        
        **Typical Fares:**
        - Short distance (1-3 stations): ₹10-20
        - Medium distance (4-8 stations): ₹20-40
        - Long distance (8+ stations): ₹40-60
        """)
    
    with tab2:
        st.markdown("""
        **Bus Travel Tips:**
        - Use Google Maps for bus routes
        - Carry exact change (₹5, ₹10 coins)
        - Board from the front, exit from rear
        - AC buses cost more but are comfortable
        - Express buses are faster but fewer stops
        
        **Typical Fares:**
        - City bus: ₹5-20
        - AC bus: ₹20-50
        - Express: ₹15-40
        """)
    
    with tab3:
        st.markdown("""
        **Auto-Rickshaw Tips:**
        - Always negotiate fare before boarding
        - Or insist on meter (if available)
        - Use apps like Ola/Uber Auto for fair prices
        - Share autos for common routes
        - Avoid autos near tourist spots (overpriced)
        
        **Typical Fares:**
        - Minimum: ₹25-30
        - Per km: ₹12-15
        - Night charges: 1.5x regular fare
        """)


def render_route_planner():
    """Render simple route planner"""
    
    st.markdown("#### 🗺️ Plan Your Route")
    
    col1, col2 = st.columns(2)
    
    with col1:
        origin = st.text_input("From", placeholder="e.g., Central Station")
    
    with col2:
        destination = st.text_input("To", placeholder="e.g., Marina Beach")
    
    if origin and destination:
        st.markdown(f"""
        <div style='background: #334155; padding: 1rem; border-radius: 8px; margin-top: 1rem;'>
            <p style='margin: 0;'>
                <a href='https://www.google.com/maps/dir/{origin}/{destination}' target='_blank' 
                   style='color: #6366f1; text-decoration: none;'>
                    📍 Get Directions on Google Maps →
                </a>
            </p>
        </div>
        """, unsafe_allow_html=True)


def render_transport_apps():
    """Render recommended transport apps"""
    
    with st.expander("📱 Recommended Transport Apps"):
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("""
            **🚕 Ride Sharing**
            - Ola
            - Uber
            - Rapido (bikes)
            """)
        
        with col2:
            st.markdown("""
            **🚌 Public Transport**
            - Google Maps
            - Chalo (Bus tracking)
            - Metro apps
            """)
        
        with col3:
            st.markdown("""
            **🚂 Train/Bus Booking**
            - IRCTC Rail Connect
            - RedBus
            - AbhiBus
            """)
