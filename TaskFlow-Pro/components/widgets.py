"""
Other UI components
"""

import streamlit as st

def render_navbar():
    """Render top navigation bar"""
    
    st.markdown("""
        <div style='
            background: linear-gradient(90deg, #6366f1, #8b5cf6);
            padding: 1rem 2rem;
            border-radius: 0 0 15px 15px;
            margin: -2rem -2rem 2rem -2rem;
            text-align: center;
        '>
            <h1 style='margin: 0; color: white; font-size: 1.8rem;'>✓ TaskFlow Pro</h1>
            <p style='margin: 0.5rem 0 0 0; color: rgba(255,255,255,0.8); font-size: 0.9rem;'>Your Personal Task Management System</p>
        </div>
    """, unsafe_allow_html=True)

def render_footer():
    """Render footer"""
    
    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
            <div style='text-align: left;'>
                <p style='font-size: 0.85rem; color: #888;'>
                    <strong>TaskFlow Pro</strong><br>
                    v1.0.0
                </p>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div style='text-align: center;'>
                <p style='font-size: 0.85rem; color: #888;'>
                    Made with ❤️ for Productivity
                </p>
            </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
            <div style='text-align: right;'>
                <p style='font-size: 0.85rem; color: #888;'>
                    © 2024 All Rights Reserved
                </p>
            </div>
        """, unsafe_allow_html=True)

def render_loading_spinner():
    """Render loading spinner"""
    
    st.markdown("""
        <div style='display: flex; justify-content: center; align-items: center; padding: 2rem;'>
            <div style='
                width: 40px;
                height: 40px;
                border: 4px solid rgba(99, 102, 241, 0.1);
                border-top: 4px solid #6366f1;
                border-radius: 50%;
                animation: spin 1s linear infinite;
            '></div>
        </div>
        <style>
            @keyframes spin {
                0% { transform: rotate(0deg); }
                100% { transform: rotate(360deg); }
            }
        </style>
    """, unsafe_allow_html=True)

def render_empty_state(title: str = "No data", message: str = "Start by creating something new!", icon: str = "📭"):
    """Render empty state"""
    
    st.markdown(f"""
        <div style='
            text-align: center;
            padding: 3rem 1rem;
            background: linear-gradient(135deg, rgba(99, 102, 241, 0.05), rgba(139, 92, 246, 0.05));
            border: 1px dashed rgba(99, 102, 241, 0.3);
            border-radius: 12px;
            margin: 2rem 0;
        '>
            <h2 style='font-size: 3rem; margin: 0;'>{icon}</h2>
            <h3 style='margin: 1rem 0 0 0; color: #ccc;'>{title}</h3>
            <p style='margin: 0.5rem 0 0 0; color: #999;'>{message}</p>
        </div>
    """, unsafe_allow_html=True)

def render_divider(style: str = "hr"):
    """Render a divider"""
    if style == "hr":
        st.markdown("---")
    else:
        st.markdown("""
            <div style='
                height: 1px;
                background: linear-gradient(90deg, transparent, rgba(99,102,241,0.3), transparent);
                margin: 1rem 0;
            '></div>
        """, unsafe_allow_html=True)

def render_confirmation_dialog(title: str, message: str):
    """Render confirmation dialog placeholder (uses st.warning instead)"""
    st.warning(f"**{title}**\n\n{message}")

def render_success_toast(message: str):
    """Render success toast"""
    st.success(message)

def render_error_toast(message: str):
    """Render error toast"""
    st.error(message)

def render_info_toast(message: str):
    """Render info toast"""
    st.info(message)
