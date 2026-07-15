"""
Registration Page
"""

import streamlit as st
from utils.auth import Auth
from utils.database import Database
from config.config import Config
from components.widgets import render_success_toast, render_error_toast

def app():
    """Registration page"""
    
    # Initialize database
    db = Database(Config.USERS_DB_PATH, Config.TASKS_DB_PATH, Config.HISTORY_DB_PATH)
    auth = Auth(db)
    
    st.markdown("""
        <div style='text-align: center; margin: 3rem 0;'>
            <h1 style='font-size: 2.5rem;'>✓ TaskFlow Pro</h1>
            <p style='color: #888; font-size: 1.1rem;'>Create Your Account</p>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("### Create New Account")
        
        with st.form("register_form"):
            full_name = st.text_input(
                "Full Name",
                placeholder="Enter your full name",
                key="register_full_name"
            )
            
            username = st.text_input(
                "Username",
                placeholder="Choose a username (3-20 characters)",
                key="register_username"
            )
            
            email = st.text_input(
                "Email",
                placeholder="Enter your email address",
                key="register_email"
            )
            
            password = st.text_input(
                "Password",
                type="password",
                placeholder="Strong password (min 8 chars, uppercase, number, special char)",
                key="register_password"
            )
            
            confirm_password = st.text_input(
                "Confirm Password",
                type="password",
                placeholder="Re-enter your password",
                key="register_confirm_password"
            )
            
            st.info("""
                **Password Requirements:**
                - Minimum 8 characters
                - At least one uppercase letter
                - At least one number
                - At least one special character (!@#$%^&*)
            """)
            
            col1, col2 = st.columns(2)
            with col1:
                submit_button = st.form_submit_button("📝 Register", use_container_width=True)
            
            with col2:
                if st.form_submit_button("🔓 Back to Login", use_container_width=True):
                    st.session_state.page = "Login"
                    st.rerun()
        
        if submit_button:
            if not all([full_name, username, email, password, confirm_password]):
                render_error_toast("❌ Please fill in all fields!")
            else:
                success, message = auth.register_user(
                    full_name, username, email, password, confirm_password
                )
                
                if success:
                    render_success_toast("✅ Registration successful! Please log in.")
                    st.session_state.page = "Login"
                    st.rerun()
                else:
                    render_error_toast(f"❌ {message}")
