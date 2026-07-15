"""
Sidebar navigation component
"""

import streamlit as st
from config.config import Config

def render_sidebar():
    """Render sidebar navigation"""
    
    with st.sidebar:
        st.markdown("---")
        
        # User Info
        if st.session_state.get(Config.SESSION_LOGGED_IN):
            st.markdown(f"### 👤 {st.session_state.get(Config.SESSION_USERNAME, 'User')}")
            st.markdown(f"*{st.session_state.get(Config.SESSION_EMAIL, '')}*")
            st.markdown("---")
        
        # Navigation
        if st.session_state.get(Config.SESSION_LOGGED_IN):
            st.markdown("### 📌 Menu")
            
            col1, col2 = st.columns(2)
            with col1:
                if st.button("📊 Dashboard", use_container_width=True):
                    st.session_state.page = "Dashboard"
                    st.rerun()
            
            with col2:
                if st.button("✓ Tasks", use_container_width=True):
                    st.session_state.page = "Todo"
                    st.rerun()
            
            col1, col2 = st.columns(2)
            with col1:
                if st.button("📜 History", use_container_width=True):
                    st.session_state.page = "History"
                    st.rerun()
            
            with col2:
                if st.button("👥 Profile", use_container_width=True):
                    st.session_state.page = "Profile"
                    st.rerun()
            
            col1, col2 = st.columns(2)
            with col1:
                if st.button("⚙️ Settings", use_container_width=True):
                    st.session_state.page = "Settings"
                    st.rerun()
            
            with col2:
                if st.button("🚪 Logout", use_container_width=True):
                    st.session_state.clear()
                    st.rerun()
            
            st.markdown("---")
        
        # Footer
        st.markdown("""
            <div style='text-align: center; margin-top: 2rem;'>
                <p style='font-size: 0.8rem; color: #888;'>
                    <strong>TaskFlow Pro</strong><br>
                    v1.0.0<br>
                    Task Management System
                </p>
            </div>
        """, unsafe_allow_html=True)
