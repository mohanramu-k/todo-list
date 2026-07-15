"""
Cards and metric display components
"""

import streamlit as st
from typing import Optional

def render_metric_card(label: str, value: any, delta: Optional[str] = None, 
                       color: str = "#6366f1", icon: str = "📊"):
    """Render a metric card"""
    
    st.markdown(f"""
        <div style='
            background: linear-gradient(135deg, {color}20, {color}10);
            border: 1px solid {color}40;
            border-radius: 10px;
            padding: 1.5rem;
            margin: 0.5rem 0;
        '>
            <div style='display: flex; justify-content: space-between; align-items: start;'>
                <div>
                    <p style='margin: 0; font-size: 0.9rem; color: #888;'>{label}</p>
                    <h2 style='margin: 0.5rem 0; color: #fff;'>{icon} {value}</h2>
                    {f'<p style="margin: 0; font-size: 0.8rem; color: {color};">{delta}</p>' if delta else ''}
                </div>
            </div>
        </div>
    """, unsafe_allow_html=True)

def render_stat_card(title: str, value: str, subtitle: str = "", icon: str = ""):
    """Render a statistics card"""
    
    with st.container():
        st.markdown(f"""
            <div style='
                background: linear-gradient(135deg, rgba(99, 102, 241, 0.1), rgba(139, 92, 246, 0.1));
                border: 1px solid rgba(99, 102, 241, 0.25);
                border-radius: 12px;
                padding: 1.5rem;
                text-align: center;
                margin: 0.5rem 0;
            '>
                <h3 style='margin: 0; font-size: 1.5rem;'>{icon}</h3>
                <p style='margin: 0.5rem 0 0 0; font-size: 0.9rem; color: #aaa;'>{title}</p>
                <h2 style='margin: 0.5rem 0; color: #fff; font-size: 2rem;'>{value}</h2>
                {f'<p style="margin: 0; font-size: 0.8rem; color: #888;">{subtitle}</p>' if subtitle else ''}
            </div>
        """, unsafe_allow_html=True)

def render_task_card(task: dict, on_complete=None, on_edit=None, on_delete=None):
    """Render a task card"""
    
    priority_colors = {
        "High": "#ef4444",
        "Medium": "#f59e0b",
        "Low": "#10b981"
    }
    
    status_icons = {
        "Pending": "⏳",
        "Completed": "✅"
    }
    
    priority_color = priority_colors.get(task.get("priority", "Low"), "#888")
    status_icon = status_icons.get(task.get("status", "Pending"), "•")
    
    col1, col2 = st.columns([0.9, 0.1])
    
    with col1:
        st.markdown(f"""
            <div style='
                background: linear-gradient(135deg, rgba(99, 102, 241, 0.08), rgba(139, 92, 246, 0.08));
                border: 1px solid rgba(99, 102, 241, 0.2);
                border-left: 4px solid {priority_color};
                border-radius: 8px;
                padding: 1rem;
                margin: 0.5rem 0;
            '>
                <div style='display: flex; justify-content: space-between; align-items: start;'>
                    <div style='flex: 1;'>
                        <h4 style='margin: 0; color: #fff;'>{status_icon} {task.get("title", "")}</h4>
                        <p style='margin: 0.5rem 0; color: #bbb; font-size: 0.9rem;'>{task.get("description", "")}</p>
                        <div style='display: flex; gap: 0.5rem; margin-top: 0.5rem; flex-wrap: wrap;'>
                            <span style='background: {priority_color}20; color: {priority_color}; padding: 0.25rem 0.5rem; border-radius: 4px; font-size: 0.8rem;'>
                                ⚡ {task.get("priority", "")}
                            </span>
                            <span style='background: rgba(99, 102, 241, 0.2); color: #6366f1; padding: 0.25rem 0.5rem; border-radius: 4px; font-size: 0.8rem;'>
                                📁 {task.get("category", "")}
                            </span>
                            <span style='background: rgba(100, 116, 139, 0.2); color: #cbd5e1; padding: 0.25rem 0.5rem; border-radius: 4px; font-size: 0.8rem;'>
                                📅 {task.get("due_date", "")}
                            </span>
                        </div>
                    </div>
                </div>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("")
        st.markdown("")
        st.markdown("")

def render_info_box(message: str, icon: str = "ℹ️", color: str = "#3b82f6"):
    """Render an info box"""
    
    st.markdown(f"""
        <div style='
            background: {color}15;
            border: 1px solid {color}40;
            border-left: 4px solid {color};
            border-radius: 8px;
            padding: 1rem;
            margin: 1rem 0;
        '>
            <p style='margin: 0; color: #fff;'>{icon} {message}</p>
        </div>
    """, unsafe_allow_html=True)

def render_success_box(message: str):
    """Render a success box"""
    render_info_box(message, "✅", "#10b981")

def render_error_box(message: str):
    """Render an error box"""
    render_info_box(message, "❌", "#ef4444")

def render_warning_box(message: str):
    """Render a warning box"""
    render_info_box(message, "⚠️", "#f59e0b")
