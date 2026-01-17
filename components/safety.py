# Safety & Emergency Module Component
import streamlit as st
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import EMERGENCY_CONTACTS


def render_safety_module(safety_info=None, city="Chennai"):
    """Render safety information and emergency contacts"""
    
    st.markdown("### 🛡️ Safety & Emergency Info")
    
    # Emergency contacts - always show
    render_emergency_contacts()
    
    # AI-generated safety info if available
    if safety_info:
        with st.expander("📋 Detailed Safety Information", expanded=False):
            st.markdown(safety_info)
    
    # General safety tips
    render_safety_tips(city)
    
    # Nearby help
    render_nearby_help(city)


def render_emergency_contacts():
    """Render emergency contact numbers"""
    
    st.markdown("#### 🚨 Emergency Contacts")
    
    cols = st.columns(3)
    
    contacts_list = list(EMERGENCY_CONTACTS.items())
    
    for i, (service, number) in enumerate(contacts_list):
        with cols[i % 3]:
            st.markdown(f"""
            <div style='background: #dc2626; padding: 0.75rem; border-radius: 8px; text-align: center; margin: 0.25rem 0;'>
                <div style='font-size: 0.8rem; color: #fecaca;'>{service}</div>
                <div style='font-size: 1.25rem; font-weight: bold; color: white;'>{number}</div>
            </div>
            """, unsafe_allow_html=True)


def render_safety_tips(city):
    """Render general safety tips"""
    
    with st.expander("💡 Safety Tips for Students", expanded=True):
        st.markdown(f"""
        **🌙 Night Travel:**
        - Avoid traveling alone after 10 PM
        - Stick to well-lit, busy areas
        - Share your live location with friends/family
        - Use verified cabs (Ola/Uber) for night travel
        
        **💰 Money Safety:**
        - Don't carry large amounts of cash
        - Keep emergency money separately
        - Use UPI payments when possible
        - Be aware in crowded places
        
        **📱 Stay Connected:**
        - Keep phone charged (carry power bank)
        - Save emergency contacts on speed dial
        - Download offline maps of {city}
        - Share itinerary with family
        
        **🎒 Belongings:**
        - Use anti-theft bags in crowded areas
        - Keep valuables in hostel lockers
        - Don't flash expensive gadgets
        - Keep copies of important documents
        
        **🚌 Transport Safety:**
        - Use authorized transport only
        - Avoid empty buses/trains at night
        - Share ride details with friends
        - Trust your instincts
        """)


def render_nearby_help(city):
    """Render nearby help locations"""
    
    with st.expander("🏥 Nearby Help Locations"):
        # City-specific hospitals and police stations
        help_locations = {
            'Chennai': {
                'hospitals': [
                    ('Apollo Hospital', 'Greams Road', '044-2829-3333'),
                    ('MIOT Hospital', 'Manapakkam', '044-4200-2288'),
                    ('Government General Hospital', 'Park Town', '044-2530-5000')
                ],
                'police': [
                    ('Commissioner Office', 'Egmore', '044-2345-1111'),
                    ('Tourist Police', 'Marina Beach', '044-2345-2222')
                ]
            },
            'Bangalore': {
                'hospitals': [
                    ('Manipal Hospital', 'HAL Road', '080-2502-4444'),
                    ('Fortis Hospital', 'Bannerghatta', '080-6621-4444'),
                    ('St. Johns Hospital', 'Koramangala', '080-2206-5000')
                ],
                'police': [
                    ('Commissioner Office', 'Infantry Road', '080-2294-3000'),
                    ('Tourist Police', 'MG Road', '080-2294-3001')
                ]
            }
        }
        
        locations = help_locations.get(city, help_locations.get('Chennai'))
        
        st.markdown("**🏥 Hospitals:**")
        for name, area, phone in locations['hospitals']:
            col1, col2, col3 = st.columns([3, 2, 2])
            with col1:
                st.write(f"🏥 {name}")
            with col2:
                st.caption(area)
            with col3:
                st.write(f"📞 {phone}")
        
        st.markdown("**🚔 Police Stations:**")
        for name, area, phone in locations['police']:
            col1, col2, col3 = st.columns([3, 2, 2])
            with col1:
                st.write(f"🚔 {name}")
            with col2:
                st.caption(area)
            with col3:
                st.write(f"📞 {phone}")


def render_safety_checklist():
    """Render pre-trip safety checklist"""
    
    with st.expander("✅ Pre-Trip Safety Checklist"):
        st.markdown("""
        **Before You Leave:**
        - [ ] Share itinerary with family
        - [ ] Download offline maps
        - [ ] Save emergency contacts
        - [ ] Pack first-aid kit
        - [ ] Carry ID proof copies
        - [ ] Check weather forecast
        - [ ] Inform hostel of arrival time
        - [ ] Keep insurance details handy
        
        **In Your Bag:**
        - [ ] Power bank (fully charged)
        - [ ] Basic medicines
        - [ ] Emergency cash (₹500-1000)
        - [ ] College ID card
        - [ ] Water bottle
        - [ ] Sunscreen (for outdoor trips)
        """)


def render_sos_button():
    """Render SOS quick action button"""
    
    st.markdown("""
    <div style='background: linear-gradient(135deg, #dc2626, #b91c1c); padding: 1rem; border-radius: 12px; text-align: center; margin: 1rem 0;'>
        <p style='color: white; margin: 0; font-weight: bold;'>🆘 In Emergency?</p>
        <p style='color: #fecaca; font-size: 0.9rem; margin: 0.5rem 0 0 0;'>
            Call <strong style='font-size: 1.5rem; color: white;'>112</strong> (Universal Emergency Number)
        </p>
    </div>
    """, unsafe_allow_html=True)
