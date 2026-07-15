"""
Login Page
"""

import streamlit as st
from utils.auth import Auth
from utils.database import Database
from config.config import Config
from components.widgets import render_success_toast, render_error_toast

def app():
    """Login page"""
    
    # Initialize database
    db = Database(Config.USERS_DB_PATH, Config.TASKS_DB_PATH, Config.HISTORY_DB_PATH)
    auth = Auth(db)
    
    st.markdown("""
        <div style='text-align: center; margin: 3rem 0;'>
            <h1 style='font-size: 2.5rem;'>✓ TaskFlow Pro</h1>
            <p style='color: #888; font-size: 1.1rem;'>Your Personal Task Management System</p>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("### Login to Your Account")
        
        with st.form("login_form"):
            username_or_email = st.text_input(
                "Username or Email",
                placeholder="Enter your username or email",
                key="login_username"
            )
            
            password = st.text_input(
                "Password",
                type="password",
                placeholder="Enter your password",
                key="login_password"
            )
            
            col1, col2 = st.columns(2)
            with col1:
                submit_button = st.form_submit_button("🔓 Login", use_container_width=True)
            
            with col2:
                if st.form_submit_button("📝 Create Account", use_container_width=True):
                    st.session_state.page = "Register"
                    st.rerun()
        
        if submit_button:
            if not username_or_email or not password:
                render_error_toast("❌ Please fill in all fields!")
            else:
                success, message, user = auth.login_user(username_or_email, password)
                
                if success:
                    st.session_state[Config.SESSION_LOGGED_IN] = True
                    st.session_state[Config.SESSION_USER_ID] = user["id"]
                    st.session_state[Config.SESSION_USERNAME] = user["username"]
                    st.session_state[Config.SESSION_EMAIL] = user["email"]
                    st.session_state[Config.SESSION_THEME] = user.get("theme", "dark")
                    st.session_state.page = "Dashboard"
                    render_success_toast("✅ Login successful!")
                    st.rerun()
                else:
                    render_error_toast(f"❌ {message}")
        
        st.markdown("---")
        st.markdown("""
            <div style='text-align: center; color: #888; font-size: 0.9rem;'>
                <p>Don't have an account? <strong>Click 'Create Account'</strong></p>
                <p>Demo credentials:</p>
                <p><code>Username: demo | Password: Demo@123</code></p>
            </div>
        """, unsafe_allow_html=True)
