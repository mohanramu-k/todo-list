"""
History Page (Recycle Bin)
"""

import streamlit as st
from utils.database import Database
from utils.helpers import paginate_items, format_datetime
from config.config import Config
from components.widgets import render_success_toast, render_error_toast, render_empty_state

def app():
    """History page showing deleted tasks (recycle bin)"""
    
    db = Database(Config.USERS_DB_PATH, Config.TASKS_DB_PATH, Config.HISTORY_DB_PATH)
    
    user_id = st.session_state.get(Config.SESSION_USER_ID)
    
    st.markdown("## 📜 Task History (Recycle Bin)")
    
    # Get user's history
    history_items = db.get_history_by_user(user_id)
    
    if not history_items:
        render_empty_state("No deleted tasks", "Tasks you delete will appear here!", "🗑️")
    else:
        st.markdown(f"**Total deleted tasks: {len(history_items)}**")
        
        # Sorting options
        col1, col2 = st.columns(2)
        with col1:
            sort_by = st.selectbox(
                "Sort by:",
                ["deleted_at", "title", "priority"],
                key="sort_history"
            )
        with col2:
            sort_order = st.radio("Order:", ["Ascending", "Descending"], horizontal=True)
        
        # Sort history
        if sort_by == "deleted_at":
            sorted_history = sorted(history_items, key=lambda x: x.get("deleted_at", ""), reverse=(sort_order == "Descending"))
        else:
            sorted_history = sorted(history_items, key=lambda x: x.get(sort_by, ""), reverse=(sort_order == "Descending"))
        
        # Pagination
        page = st.session_state.get("history_page", 1)
        paginated_history, total_pages, _, _ = paginate_items(sorted_history, page, Config.ITEMS_PER_PAGE)
        
        # Display history items
        for item in paginated_history:
            col1, col2 = st.columns([0.85, 0.15])
            
            with col1:
                priority_color = {
                    "High": "#ef4444",
                    "Medium": "#f59e0b",
                    "Low": "#10b981"
                }.get(item.get("priority", "Low"), "#888")
                
                st.markdown(f"""
                    <div style='
                        background: linear-gradient(135deg, rgba(99, 102, 241, 0.08), rgba(139, 92, 246, 0.08));
                        border: 1px solid rgba(99, 102, 241, 0.2);
                        border-left: 4px solid {priority_color};
                        border-radius: 8px;
                        padding: 1rem;
                        margin: 0.5rem 0;
                    '>
                        <h4 style='margin: 0;'>🗑️ {item.get("title")}</h4>
                        <p style='margin: 0.5rem 0; color: #bbb; font-size: 0.9rem;'>{item.get("description")}</p>
                        <div style='display: flex; gap: 0.5rem; margin-top: 0.5rem; flex-wrap: wrap;'>
                            <span style='background: {priority_color}20; color: {priority_color}; padding: 0.25rem 0.5rem; border-radius: 4px; font-size: 0.8rem;'>
                                ⚡ {item.get("priority")}
                            </span>
                            <span style='background: rgba(99, 102, 241, 0.2); color: #6366f1; padding: 0.25rem 0.5rem; border-radius: 4px; font-size: 0.8rem;'>
                                📁 {item.get("category")}
                            </span>
                            <span style='background: rgba(100, 116, 139, 0.2); color: #cbd5e1; padding: 0.25rem 0.5rem; border-radius: 4px; font-size: 0.8rem;'>
                                🗑️ Deleted by {item.get("deleted_by")} on {item.get("deleted_at", "").split()[0]}
                            </span>
                        </div>
                    </div>
                """, unsafe_allow_html=True)
            
            with col2:
                action_col1, action_col2 = st.columns(2)
                
                with action_col1:
                    if st.button("♻️", key=f"restore_{item['id']}", help="Restore task"):
                        # Restore task
                        restored_item = db.restore_from_history(item['id'])
                        if restored_item:
                            task = {
                                "id": restored_item['id'],
                                "user_id": user_id,
                                "title": restored_item['title'],
                                "description": restored_item['description'],
                                "category": restored_item['category'],
                                "priority": restored_item['priority'],
                                "due_date": restored_item['due_date'],
                                "status": restored_item['status'],
                                "created_at": restored_item['created_at'],
                                "updated_at": restored_item['updated_at']
                            }
                            db.add_task(task)
                            render_success_toast("✅ Task restored successfully!")
                            st.rerun()
                
                with action_col2:
                    if st.button("✕", key=f"perm_delete_{item['id']}", help="Permanently delete"):
                        if db.delete_from_history(item['id']):
                            render_success_toast("✅ Task permanently deleted!")
                            st.rerun()
        
        # Pagination controls
        col1, col2, col3 = st.columns(3)
        with col1:
            if page > 1 and st.button("⬅️ Previous"):
                st.session_state.history_page = page - 1
                st.rerun()
        
        with col2:
            st.markdown(f"<div style='text-align: center;'>Page {page} of {total_pages}</div>", unsafe_allow_html=True)
        
        with col3:
            if page < total_pages and st.button("Next ➡️"):
                st.session_state.history_page = page + 1
                st.rerun()
        
        st.markdown("---")
        st.info("💡 **Tip:** Deleted tasks can be restored from here or permanently deleted. Permanent deletion cannot be undone!")
