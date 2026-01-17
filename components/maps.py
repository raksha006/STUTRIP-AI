# Maps Component for Route Visualization
import streamlit as st
import urllib.parse


def render_map(city, locations=None):
    """Render an embedded map for the trip"""
    
    st.markdown("### 🗺️ Trip Route Map")
    
    if not locations:
        # Default to city center
        locations = [city]
    
    # Create OpenStreetMap embed URL
    # Using city coordinates for major Indian cities
    city_coords = {
        'Chennai': (13.0827, 80.2707),
        'Bangalore': (12.9716, 77.5946),
        'Mumbai': (19.0760, 72.8777),
        'Delhi': (28.6139, 77.2090),
        'Hyderabad': (17.3850, 78.4867),
        'Kolkata': (22.5726, 88.3639),
        'Jaipur': (26.9124, 75.7873),
        'Goa': (15.2993, 74.1240),
        'Kochi': (9.9312, 76.2673),
        'Pondicherry': (11.9416, 79.8083)
    }
    
    lat, lon = city_coords.get(city, (13.0827, 80.2707))
    
    # OpenStreetMap embed
    osm_url = f"https://www.openstreetmap.org/export/embed.html?bbox={lon-0.1}%2C{lat-0.1}%2C{lon+0.1}%2C{lat+0.1}&layer=mapnik&marker={lat}%2C{lon}"
    
    # Display map
    st.components.v1.iframe(osm_url, height=400, scrolling=True)
    
    # Google Maps link
    st.markdown(f"""
    <div style='text-align: center; padding: 1rem;'>
        <a href='https://www.google.com/maps/place/{city}' target='_blank' 
           style='background: #6366f1; color: white; padding: 0.5rem 1rem; border-radius: 8px; text-decoration: none;'>
            🗺️ Open in Google Maps
        </a>
    </div>
    """, unsafe_allow_html=True)


def render_directions(origin, destination, mode="transit"):
    """Render directions between two places"""
    
    # URL encode the locations
    origin_encoded = urllib.parse.quote(origin)
    dest_encoded = urllib.parse.quote(destination)
    
    # Google Maps directions URL
    maps_url = f"https://www.google.com/maps/dir/?api=1&origin={origin_encoded}&destination={dest_encoded}&travelmode={mode}"
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        st.markdown(f"**{origin}** → **{destination}**")
    
    with col2:
        st.markdown(f"[📍 Get Directions]({maps_url})")


def render_route_list(itinerary_text, city):
    """Extract and display route list from itinerary"""
    
    st.markdown("### 📍 Places in Your Itinerary")
    
    # Common tourist places by city
    city_places = {
        'Chennai': [
            ('Marina Beach', 'Beach & Waterfront'),
            ('Fort St. George', 'History & Heritage'),
            ('Kapaleeshwarar Temple', 'Temple'),
            ('Government Museum', 'Museum'),
            ('T. Nagar', 'Shopping'),
            ('Besant Nagar', 'Beach & Food')
        ],
        'Bangalore': [
            ('Cubbon Park', 'Nature & Parks'),
            ('Lalbagh Botanical Garden', 'Nature'),
            ('MG Road', 'Shopping'),
            ('Bangalore Palace', 'Heritage'),
            ('Indiranagar', 'Food & Nightlife'),
            ('Koramangala', 'Food & Shopping')
        ],
        'Mumbai': [
            ('Gateway of India', 'Heritage'),
            ('Marine Drive', 'Waterfront'),
            ('Juhu Beach', 'Beach'),
            ('Colaba', 'Shopping'),
            ('Bandra', 'Food & Culture'),
            ('Crawford Market', 'Shopping')
        ]
    }
    
    places = city_places.get(city, [])
    
    if places:
        for place, category in places:
            col1, col2, col3 = st.columns([3, 2, 1])
            with col1:
                st.write(f"📍 {place}")
            with col2:
                st.caption(category)
            with col3:
                maps_link = f"https://www.google.com/maps/search/{urllib.parse.quote(place + ' ' + city)}"
                st.markdown(f"[Map]({maps_link})")
    else:
        st.info("Generate an itinerary to see the places!")


def render_distance_matrix():
    """Render estimated distances between locations"""
    
    st.markdown("### 📏 Estimated Distances")
    
    st.markdown("""
    | From | To | Distance | Time | Transport |
    |------|-----|----------|------|-----------|
    | Central Station | Marina Beach | 3 km | 15 min | Auto ₹50 |
    | Marina Beach | Fort St. George | 2 km | 10 min | Walk/Auto ₹30 |
    | Fort St. George | T. Nagar | 7 km | 30 min | Bus ₹15 |
    
    *Distances are approximate. Use Google Maps for real-time navigation.*
    """)
