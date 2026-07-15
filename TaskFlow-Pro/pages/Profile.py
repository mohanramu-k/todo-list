"""
Profile Page
"""

import streamlit as st
from utils.database import Database
from utils.security import hash_password, verify_password
from utils.validators import validate_email, validate_password, validate_passwords_match
from utils.helpers import get_current_datetime, get_task_statistics
from config.config import Config
from components.widgets import render_success_toast, render_error_toast

def app():
    """User profile management page"""
    
    db = Database(Config.USERS_DB_PATH, Config.TASKS_DB_PATH, Config.HISTORY_DB_PATH)
    
    user_id = st.session_state.get(Config.SESSION_USER_ID)
    user = db.get_user_by_id(user_id)
    
    if not user:
        st.error("User not found!")
        return
    
    st.markdown("## 👤 My Profile")
    
    tab1, tab2, tab3 = st.tabs(["📋 Profile Info", "🔐 Change Password", "📊 Statistics"])
    
    with tab1:
        st.markdown("### Personal Information")
        
        with st.form("profile_form"):
            full_name = st.text_input("Full Name", value=user.get("full_name", ""))
            email = st.text_input("Email", value=user.get("email", ""))
            username = st.text_input("Username", value=user.get("username", ""), disabled=True)
            
            bio = st.text_area("Bio", value=user.get("bio", ""), placeholder="Tell us about yourself...", max_chars=500)
            
            col1, col2 = st.columns(2)
            with col1:
                theme = st.selectbox("Theme", ["Dark", "Light"], index=0 if user.get("theme", "dark") == "dark" else 1)
            
            with col2:
                st.markdown("")
            
            if st.form_submit_button("💾 Save Changes", use_container_width=True):
                valid, msg = validate_email(email)
                if not valid:
                    render_error_toast(f"❌ {msg}")
                    return
                
                # Check if email changed and if new email already exists
                if email != user.get("email"):
                    existing_user = db.get_user_by_email(email)
                    if existing_user:
                        render_error_toast("❌ Email already in use!")
                        return
                
                update_data = {
                    "full_name": full_name,
                    "email": email,
                    "bio": bio,
                    "theme": theme.lower(),
                    "updated_at": get_current_datetime()
                }
                
                if db.update_user(user_id, update_data):
                    st.session_state[Config.SESSION_EMAIL] = email
                    st.session_state[Config.SESSION_THEME] = theme.lower()
                    render_success_toast("✅ Profile updated successfully!")
                    st.rerun()
                else:
                    render_error_toast("❌ Failed to update profile!")
        
        st.markdown("---")
        st.markdown("### Account Information")
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown(f"**Member Since:** {user.get('created_at', 'N/A')}")
        
        with col2:
            st.markdown(f"**Last Updated:** {user.get('updated_at', 'N/A')}")
    
    with tab2:
        st.markdown("### Change Password")
        
        with st.form("password_form"):
            current_password = st.text_input("Current Password", type="password")
            new_password = st.text_input("New Password", type="password")
            confirm_password = st.text_input("Confirm New Password", type="password")
            
            st.info("""
                **Password Requirements:**
                - Minimum 8 characters
                - At least one uppercase letter
                - At least one number
                - At least one special character (!@#$%^&*)
            """)
            
            if st.form_submit_button("🔐 Change Password", use_container_width=True):
                if not all([current_password, new_password, confirm_password]):
                    render_error_toast("❌ Please fill in all fields!")
                    return
                
                # Verify current password
                if not verify_password(current_password, user.get("password", "")):
                    render_error_toast("❌ Current password is incorrect!")
                    return
                
                # Validate new password
                valid, msg = validate_password(new_password)
                if not valid:
                    render_error_toast(f"❌ {msg}")
                    return
                
                # Check passwords match
                valid, msg = validate_passwords_match(new_password, confirm_password)
                if not valid:
                    render_error_toast(f"❌ {msg}")
                    return
                
                # Update password
                update_data = {
                    "password": hash_password(new_password),
                    "updated_at": get_current_datetime()
                }
                
                if db.update_user(user_id, update_data):
                    render_success_toast("✅ Password changed successfully!")
                else:
                    render_error_toast("❌ Failed to change password!")
    
    with tab3:
        st.markdown("### Task Statistics")
        
        tasks = db.get_tasks_by_user(user_id)
        stats = get_task_statistics(tasks)
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Tasks", stats["total"])
        
        with col2:
            st.metric("Completed", stats["completed"])
        
        with col3:
            st.metric("Pending", stats["pending"])
        
        with col4:
            st.metric("High Priority", stats["high_priority"])
        
        st.markdown("---")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### Task Distribution")
            by_priority = {
                "High": len([t for t in tasks if t.get("priority") == "High"]),
                "Medium": len([t for t in tasks if t.get("priority") == "Medium"]),
                "Low": len([t for t in tasks if t.get("priority") == "Low"])
            }
            st.bar_chart(by_priority)
        
        with col2:
            st.markdown("### Task Status")
            by_status = {
                "Pending": len([t for t in tasks if t.get("status") == "Pending"]),
                "Completed": len([t for t in tasks if t.get("status") == "Completed"])
            }
            st.bar_chart(by_status)
