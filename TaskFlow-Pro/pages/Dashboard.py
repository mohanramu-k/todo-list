"""
Dashboard Page
"""

import streamlit as st
from datetime import datetime
from utils.database import Database
from utils.helpers import get_task_statistics, is_date_today, is_date_overdue
from config.config import Config
from components.cards import render_metric_card, render_stat_card, render_info_box

def app():
    """Dashboard page with analytics"""
    
    db = Database(Config.USERS_DB_PATH, Config.TASKS_DB_PATH, Config.HISTORY_DB_PATH)
    
    user_id = st.session_state.get(Config.SESSION_USER_ID)
    username = st.session_state.get(Config.SESSION_USERNAME)
    
    st.markdown(f"### 👋 Welcome, {username}!")
    
    # Get user's tasks
    tasks = db.get_tasks_by_user(user_id)
    stats = get_task_statistics(tasks)
    
    # Key metrics
    st.markdown("## 📊 Overview")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        render_stat_card("Total Tasks", str(stats["total"]), icon="📋")
    
    with col2:
        render_stat_card("Completed", str(stats["completed"]), icon="✅")
    
    with col3:
        render_stat_card("Pending", str(stats["pending"]), icon="⏳")
    
    with col4:
        render_stat_card("High Priority", str(stats["high_priority"]), icon="⚡")
    
    # Statistics
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📈 Completion Rate")
        st.progress(stats["completion_percentage"] / 100)
        st.markdown(f"**{stats['completion_percentage']}%** Complete")
    
    with col2:
        st.markdown("### 📅 Today's Tasks")
        today_tasks = [t for t in tasks if is_date_today(t.get("due_date", ""))]
        st.markdown(f"**{len(today_tasks)}** tasks due today")
    
    # Recent tasks
    st.markdown("---")
    st.markdown("## 📋 Recent Tasks")
    
    if tasks:
        # Sort by created date (newest first)
        sorted_tasks = sorted(tasks, key=lambda x: x.get("created_at", ""), reverse=True)[:5]
        
        for task in sorted_tasks:
            status_icon = "✅" if task.get("status") == "Completed" else "⏳"
            priority_color = {
                "High": "#ef4444",
                "Medium": "#f59e0b",
                "Low": "#10b981"
            }.get(task.get("priority", "Low"), "#888")
            
            is_overdue = is_date_overdue(task.get("due_date", "")) and task.get("status") != "Completed"
            overdue_text = " 🔴 OVERDUE" if is_overdue else ""
            
            st.markdown(f"""
                <div style='
                    background: linear-gradient(135deg, rgba(99, 102, 241, 0.08), rgba(139, 92, 246, 0.08));
                    border: 1px solid rgba(99, 102, 241, 0.2);
                    border-left: 4px solid {priority_color};
                    border-radius: 8px;
                    padding: 1rem;
                    margin: 0.5rem 0;
                '>
                    <div style='display: flex; justify-content: space-between;'>
                        <div>
                            <h4 style='margin: 0;'>{status_icon} {task.get("title")}</h4>
                            <p style='margin: 0.5rem 0 0 0; color: #aaa; font-size: 0.9rem;'>{task.get("description")}</p>
                        </div>
                        <div style='text-align: right;'>
                            <span style='background: {priority_color}20; color: {priority_color}; padding: 0.25rem 0.5rem; border-radius: 4px; font-size: 0.8rem;'>
                                {task.get("priority")}
                            </span>
                            <p style='margin: 0.5rem 0 0 0; font-size: 0.85rem; color: #bbb;'>📅 {task.get("due_date")}{overdue_text}</p>
                        </div>
                    </div>
                </div>
            """, unsafe_allow_html=True)
    else:
        st.info("📋 No tasks yet. Create your first task in the Tasks section!")
    
    # Quick actions
    st.markdown("---")
    st.markdown("## ⚡ Quick Actions")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("➕ Create New Task", use_container_width=True):
            st.session_state.page = "Todo"
            st.rerun()
    
    with col2:
        if st.button("📜 View History", use_container_width=True):
            st.session_state.page = "History"
            st.rerun()
    
    with col3:
        if st.button("👥 My Profile", use_container_width=True):
            st.session_state.page = "Profile"
            st.rerun()
