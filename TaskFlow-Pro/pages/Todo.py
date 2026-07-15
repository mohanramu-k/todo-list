"""
Todo Management Page
"""

import streamlit as st
from datetime import datetime
from utils.database import Database
from utils.helpers import (
    generate_task_id, get_current_datetime, sort_tasks, filter_tasks,
    search_tasks, paginate_items, is_date_overdue
)
from utils.validators import validate_task_data
from config.config import Config
from components.widgets import render_success_toast, render_error_toast, render_empty_state

def app():
    """Todo management page with full CRUD operations"""
    
    db = Database(Config.USERS_DB_PATH, Config.TASKS_DB_PATH, Config.HISTORY_DB_PATH)
    
    user_id = st.session_state.get(Config.SESSION_USER_ID)
    
    st.markdown("## ✓ Task Management")
    
    # Tabs for different views
    tab1, tab2, tab3 = st.tabs(["📋 All Tasks", "➕ Create Task", "🔍 Search & Filter"])
    
    with tab1:
        st.markdown("### Your Tasks")
        
        # Get all tasks for user
        tasks = db.get_tasks_by_user(user_id)
        
        if not tasks:
            render_empty_state("No tasks", "Create your first task in the 'Create Task' tab!", "📭")
        else:
            # Sorting options
            col1, col2 = st.columns(2)
            with col1:
                sort_by = st.selectbox(
                    "Sort by:",
                    ["created_at", "title", "priority", "due_date", "status"],
                    key="sort_tasks"
                )
            with col2:
                sort_order = st.radio("Order:", ["Ascending", "Descending"], horizontal=True)
            
            sorted_tasks = sort_tasks(tasks, sort_by, sort_order == "Descending")
            
            # Pagination
            page = st.session_state.get("task_page", 1)
            paginated_tasks, total_pages, _, _ = paginate_items(sorted_tasks, page, Config.ITEMS_PER_PAGE)
            
            # Display tasks
            for idx, task in enumerate(paginated_tasks):
                col1, col2 = st.columns([0.85, 0.15])
                
                with col1:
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
                            <h4 style='margin: 0;'>{status_icon} {task.get("title")}</h4>
                            <p style='margin: 0.5rem 0; color: #bbb; font-size: 0.9rem;'>{task.get("description")}</p>
                            <div style='display: flex; gap: 0.5rem; margin-top: 0.5rem; flex-wrap: wrap;'>
                                <span style='background: {priority_color}20; color: {priority_color}; padding: 0.25rem 0.5rem; border-radius: 4px; font-size: 0.8rem;'>
                                    ⚡ {task.get("priority")}
                                </span>
                                <span style='background: rgba(99, 102, 241, 0.2); color: #6366f1; padding: 0.25rem 0.5rem; border-radius: 4px; font-size: 0.8rem;'>
                                    📁 {task.get("category")}
                                </span>
                                <span style='background: rgba(100, 116, 139, 0.2); color: #cbd5e1; padding: 0.25rem 0.5rem; border-radius: 4px; font-size: 0.8rem;'>
                                    📅 {task.get("due_date")}{overdue_text}
                                </span>
                            </div>
                        </div>
                    """, unsafe_allow_html=True)
                
                with col2:
                    action_col1, action_col2, action_col3 = st.columns(3)
                    
                    with action_col1:
                        if st.button("✏️", key=f"edit_{task['id']}", help="Edit task"):
                            st.session_state.edit_task_id = task['id']
                    
                    with action_col2:
                        if st.button("✓", key=f"complete_{task['id']}", help="Mark complete"):
                            task['status'] = "Completed"
                            task['updated_at'] = get_current_datetime()
                            db.update_task(task['id'], task)
                            render_success_toast("✅ Task marked complete!")
                            st.rerun()
                    
                    with action_col3:
                        if st.button("🗑️", key=f"delete_{task['id']}", help="Delete task"):
                            deleted_task = db.delete_task(task['id'])
                            if deleted_task:
                                history_item = {
                                    "id": deleted_task['id'],
                                    "user_id": user_id,
                                    "title": deleted_task['title'],
                                    "description": deleted_task['description'],
                                    "category": deleted_task['category'],
                                    "priority": deleted_task['priority'],
                                    "due_date": deleted_task['due_date'],
                                    "status": deleted_task['status'],
                                    "created_at": deleted_task['created_at'],
                                    "deleted_at": get_current_datetime(),
                                    "deleted_by": st.session_state.get(Config.SESSION_USERNAME)
                                }
                                db.add_to_history(history_item)
                                render_success_toast("✅ Task moved to history!")
                                st.rerun()
            
            # Pagination controls
            col1, col2, col3 = st.columns(3)
            with col1:
                if page > 1 and st.button("⬅️ Previous"):
                    st.session_state.task_page = page - 1
                    st.rerun()
            
            with col2:
                st.markdown(f"<div style='text-align: center;'>Page {page} of {total_pages}</div>", unsafe_allow_html=True)
            
            with col3:
                if page < total_pages and st.button("Next ➡️"):
                    st.session_state.task_page = page + 1
                    st.rerun()
    
    with tab2:
        st.markdown("### Create New Task")
        
        with st.form("create_task_form"):
            title = st.text_input("Task Title", placeholder="What needs to be done?")
            description = st.text_area("Description", placeholder="Add details...")
            
            col1, col2 = st.columns(2)
            with col1:
                category = st.selectbox("Category", Config.TASK_CATEGORIES)
                priority = st.selectbox("Priority", Config.TASK_PRIORITIES)
            
            with col2:
                due_date = st.date_input("Due Date")
                status = "Pending"
            
            if st.form_submit_button("➕ Create Task", use_container_width=True):
                valid, msg = validate_task_data(title, description, category, priority, str(due_date))
                
                if not valid:
                    render_error_toast(f"❌ {msg}")
                elif db.task_exists(user_id, title):
                    render_error_toast("❌ Task with this title already exists!")
                else:
                    new_task = {
                        "id": generate_task_id(),
                        "user_id": user_id,
                        "title": title,
                        "description": description,
                        "category": category,
                        "priority": priority,
                        "due_date": str(due_date),
                        "status": status,
                        "created_at": get_current_datetime(),
                        "updated_at": get_current_datetime()
                    }
                    
                    if db.add_task(new_task):
                        render_success_toast("✅ Task created successfully!")
                        st.session_state.task_page = 1
                        st.rerun()
                    else:
                        render_error_toast("❌ Failed to create task!")
    
    with tab3:
        st.markdown("### Search & Filter Tasks")
        
        col1, col2 = st.columns(2)
        
        with col1:
            search_query = st.text_input("Search by title or description")
        
        with col2:
            st.markdown("")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            filter_category = st.selectbox("Filter by Category", ["All"] + Config.TASK_CATEGORIES, key="filter_category")
        
        with col2:
            filter_priority = st.selectbox("Filter by Priority", ["All"] + Config.TASK_PRIORITIES, key="filter_priority")
        
        with col3:
            filter_status = st.selectbox("Filter by Status", ["All"] + Config.TASK_STATUS, key="filter_status")
        
        # Apply filters
        filtered_tasks = db.get_tasks_by_user(user_id)
        
        if search_query:
            filtered_tasks = search_tasks(filtered_tasks, search_query)
        
        filtered_tasks = filter_tasks(filtered_tasks, filter_category, filter_priority, filter_status)
        
        if not filtered_tasks:
            render_empty_state("No tasks found", "Try adjusting your search or filters!", "🔍")
        else:
            st.markdown(f"**Found {len(filtered_tasks)} task(s)**")
            
            for task in filtered_tasks:
                status_icon = "✅" if task.get("status") == "Completed" else "⏳"
                priority_color = {
                    "High": "#ef4444",
                    "Medium": "#f59e0b",
                    "Low": "#10b981"
                }.get(task.get("priority", "Low"), "#888")
                
                st.markdown(f"""
                    <div style='
                        background: linear-gradient(135deg, rgba(99, 102, 241, 0.08), rgba(139, 92, 246, 0.08));
                        border: 1px solid rgba(99, 102, 241, 0.2);
                        border-left: 4px solid {priority_color};
                        border-radius: 8px;
                        padding: 1rem;
                        margin: 0.5rem 0;
                    '>
                        <h4 style='margin: 0;'>{status_icon} {task.get("title")}</h4>
                        <p style='margin: 0.5rem 0; color: #bbb;'>{task.get("description")}</p>
                        <div style='font-size: 0.85rem; color: #999;'>
                            {task.get("category")} • {task.get("priority")} • {task.get("due_date")}
                        </div>
                    </div>
                """, unsafe_allow_html=True)
