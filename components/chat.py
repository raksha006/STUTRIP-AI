# Chat Component for AI Assistant
import streamlit as st


def render_chat_interface():
    """Render the chat interface for itinerary modifications"""
    
    st.markdown("### 💬 Chat with AI Assistant")
    st.caption("Ask me to modify your itinerary! Examples: 'Add shopping near Marina Beach', 'Remove expensive places'")
    
    # Display chat history
    chat_history = st.session_state.get('chat_history', [])
    
    # Chat container
    chat_container = st.container()
    
    with chat_container:
        for message in chat_history:
            role = message.get('role', 'user')
            content = message.get('content', '')
            
            if role == 'user':
                with st.chat_message("user", avatar="🧑‍🎓"):
                    st.write(content)
            else:
                with st.chat_message("assistant", avatar="🤖"):
                    st.write(content)
    
    # Chat input
    user_input = st.chat_input(
        "Ask me to modify your itinerary...",
        key="chat_input"
    )
    
    return user_input


def add_to_chat(role, content):
    """Add a message to chat history"""
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []
    
    st.session_state.chat_history.append({
        'role': role,
        'content': content
    })


def clear_chat():
    """Clear chat history"""
    st.session_state.chat_history = []


def render_quick_actions():
    """Render quick action buttons for common modifications"""
    
    st.markdown("**Quick Actions:**")
    
    col1, col2, col3, col4 = st.columns(4)
    
    actions = {
        'add_food': None,
        'add_shopping': None,
        'remove_expensive': None,
        'shorter_trip': None
    }
    
    with col1:
        if st.button("🍜 Add Food Spots", use_container_width=True, key="qa_food"):
            actions['add_food'] = "Add more local food spots and street food options to the itinerary"
    
    with col2:
        if st.button("🛍️ Add Shopping", use_container_width=True, key="qa_shop"):
            actions['add_shopping'] = "Add budget shopping spots and local markets to the itinerary"
    
    with col3:
        if st.button("💰 Cut Costs", use_container_width=True, key="qa_cheap"):
            actions['remove_expensive'] = "Remove expensive activities and replace with free alternatives"
    
    with col4:
        if st.button("⏱️ Shorter Trip", use_container_width=True, key="qa_short"):
            actions['shorter_trip'] = "Condense the itinerary to fit in less time with the highlights only"
    
    # Return any action that was clicked
    for action, prompt in actions.items():
        if prompt:
            return prompt
    
    return None


def render_chat_suggestions():
    """Render suggestion chips for chat"""
    
    suggestions = [
        "Add more vegetarian restaurants",
        "Include Instagram-worthy spots",
        "Add nightlife options",
        "Focus more on history",
        "Add beach activities",
        "Include student hangouts"
    ]
    
    st.markdown("**💡 Try asking:**")
    
    # Create columns for suggestions
    cols = st.columns(3)
    selected_suggestion = None
    
    for i, suggestion in enumerate(suggestions):
        with cols[i % 3]:
            if st.button(suggestion, key=f"sug_{i}", use_container_width=True):
                selected_suggestion = suggestion
    
    return selected_suggestion
