"""
Settings Page
"""

import streamlit as st
from utils.database import Database
from utils.helpers import get_current_datetime
from config.config import Config
from components.widgets import render_success_toast, render_error_toast, render_info_box

def app():
    """Application settings page"""
    
    db = Database(Config.USERS_DB_PATH, Config.TASKS_DB_PATH, Config.HISTORY_DB_PATH)
    
    user_id = st.session_state.get(Config.SESSION_USER_ID)
    user = db.get_user_by_id(user_id)
    
    if not user:
        st.error("User not found!")
        return
    
    st.markdown("## ⚙️ Settings")
    
    tab1, tab2, tab3 = st.tabs(["🎨 Appearance", "🔔 Notifications", "ℹ️ About"])
    
    with tab1:
        st.markdown("### Appearance Settings")
        
        with st.form("appearance_form"):
            theme = st.selectbox(
                "Theme",
                ["Dark", "Light"],
                index=0 if user.get("theme", "dark") == "dark" else 1,
                help="Choose your preferred theme"
            )
            
            accent_color = st.selectbox(
                "Accent Color",
                ["Purple (Default)", "Blue", "Green", "Orange"],
                help="Choose accent color for UI elements"
            )
            
            compact_mode = st.checkbox(
                "Compact Mode",
                help="Reduce spacing between elements"
            )
            
            if st.form_submit_button("💾 Save Appearance Settings", use_container_width=True):
                update_data = {
                    "theme": theme.lower(),
                    "updated_at": get_current_datetime()
                }
                
                if db.update_user(user_id, update_data):
                    st.session_state[Config.SESSION_THEME] = theme.lower()
                    render_success_toast("✅ Appearance settings updated!")
                else:
                    render_error_toast("❌ Failed to update settings!")
    
    with tab2:
        st.markdown("### Notification Settings")
        
        with st.form("notification_form"):
            email_notifications = st.checkbox(
                "Email Notifications",
                value=True,
                help="Receive email notifications for task reminders"
            )
            
            task_reminders = st.checkbox(
                "Task Reminders",
                value=True,
                help="Get reminders for upcoming due tasks"
            )
            
            overdue_alerts = st.checkbox(
                "Overdue Alerts",
                value=True,
                help="Alert me about overdue tasks"
            )
            
            completion_notifications = st.checkbox(
                "Completion Notifications",
                value=True,
                help="Notify me when tasks are completed"
            )
            
            if st.form_submit_button("💾 Save Notification Settings", use_container_width=True):
                render_success_toast("✅ Notification settings updated!")
        
        st.markdown("---")
        st.info("💡 **Note:** Notification settings will be fully functional in future updates.")
    
    with tab3:
        st.markdown("### About TaskFlow Pro")
        
        render_info_box("**TaskFlow Pro v1.0.0**\n\nYour Personal Task Management System", "ℹ️", "#3b82f6")
        
        st.markdown("""
        #### Features
        - ✓ Create, edit, and delete tasks
        - ✓ Organize tasks by category and priority
        - ✓ Track task completion
        - ✓ Recycle bin for deleted tasks
        - ✓ User authentication and profiles
        - ✓ Task statistics and analytics
        - ✓ Dark and light themes
        - ✓ Responsive design
        
        #### Technology Stack
        - **Framework:** Streamlit
        - **Backend:** Python 3.12+
        - **Database:** JSON
        - **Security:** bcrypt for password hashing
        - **Additional Libraries:** pandas, plotly, pillow
        
        #### Developer
        TaskFlow Development Team
        
        #### License
        © 2024 TaskFlow Pro. All rights reserved.
        
        #### Support
        For issues, suggestions, or feature requests, please contact support@taskflow.app
        """)
        
        st.markdown("---")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("📧 **Contact:** support@taskflow.app")
        
        with col2:
            st.markdown("🌐 **Website:** www.taskflow.app")
        
        with col3:
            st.markdown("📱 **Mobile App:** Coming soon")
