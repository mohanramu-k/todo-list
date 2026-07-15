"""
Navbar component
"""

import streamlit as st

def render_navbar():
    """Render top navigation bar with branding"""
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col1:
        st.markdown("### ✓ TaskFlow")
    
    with col2:
        st.markdown("<div style='text-align: center;'></div>", unsafe_allow_html=True)
    
    with col3:
        if st.session_state.get("logged_in"):
            st.markdown(f"*Hello, {st.session_state.get('username', 'User')}!*", help="Your profile")
    
    st.markdown("---")
