"""
TaskFlow Pro - Main Application
Production-ready Streamlit To-Do List Management System
"""

import streamlit as st
from config.config import Config
from components.sidebar import render_sidebar
from components.widgets import render_navbar, render_footer
from pages import Login, Register, Dashboard, Todo, History, Profile, Settings

# Set page configuration
st.set_page_config(
    page_title=Config.PAGE_TITLE,
    page_icon=Config.PAGE_ICON,
    layout=Config.PAGE_LAYOUT,
    initial_sidebar_state="expanded"
)

# Apply custom CSS
st.markdown("""
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        html, body, [data-testid="stAppViewContainer"] {
            background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
            color: #f1f5f9;
        }
        
        [data-testid="stSidebar"] {
            background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
            border-right: 1px solid rgba(99, 102, 241, 0.2);
        }
        
        [data-testid="stMainBlockContainer"] {
            padding: 2rem;
        }
        
        h1, h2, h3, h4, h5, h6 {
            color: #f1f5f9 !important;
        }
        
        p, div {
            color: #cbd5e1 !important;
        }
        
        .stButton > button {
            background: linear-gradient(135deg, #6366f1, #8b5cf6);
            color: white;
            border: none;
            border-radius: 8px;
            padding: 0.5rem 1rem;
            font-weight: 500;
            transition: all 0.3s ease;
        }
        
        .stButton > button:hover {
            background: linear-gradient(135deg, #4f46e5, #7c3aed);
            transform: translateY(-2px);
        }
        
        .stTextInput > div > div > input,
        .stTextArea > div > div > textarea,
        .stSelectbox > div > div > select,
        .stDateInput > div > div > input {
            background: rgba(30, 41, 59, 0.8) !important;
            color: #f1f5f9 !important;
            border: 1px solid rgba(99, 102, 241, 0.3) !important;
            border-radius: 8px !important;
        }
        
        .stSuccess {
            background: linear-gradient(135deg, rgba(16, 185, 129, 0.1), rgba(16, 185, 129, 0.05));
            border: 1px solid rgba(16, 185, 129, 0.3);
            border-radius: 8px;
        }
        
        .stError {
            background: linear-gradient(135deg, rgba(239, 68, 68, 0.1), rgba(239, 68, 68, 0.05));
            border: 1px solid rgba(239, 68, 68, 0.3);
            border-radius: 8px;
        }
        
        .stInfo {
            background: linear-gradient(135deg, rgba(59, 130, 246, 0.1), rgba(59, 130, 246, 0.05));
            border: 1px solid rgba(59, 130, 246, 0.3);
            border-radius: 8px;
        }
        
        .stWarning {
            background: linear-gradient(135deg, rgba(245, 158, 11, 0.1), rgba(245, 158, 11, 0.05));
            border: 1px solid rgba(245, 158, 11, 0.3);
            border-radius: 8px;
        }
        
        .stMetric {
            background: linear-gradient(135deg, rgba(99, 102, 241, 0.1), rgba(139, 92, 246, 0.1));
            border: 1px solid rgba(99, 102, 241, 0.2);
            border-radius: 12px;
            padding: 1.5rem;
        }
        
        [data-testid="stTabs"] [aria-selected="true"] {
            color: #6366f1 !important;
            border-bottom: 2px solid #6366f1 !important;
        }
        
        [data-testid="stCheckbox"] > label > div {
            color: #cbd5e1 !important;
        }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if "page" not in st.session_state:
    st.session_state.page = "Login"

if "logged_in" not in st.session_state:
    st.session_state[Config.SESSION_LOGGED_IN] = False

# Render appropriate page based on login status
if not st.session_state.get(Config.SESSION_LOGGED_IN):
    if st.session_state.page == "Register":
        Register.app()
    else:
        Login.app()
else:
    # Render sidebar for authenticated users
    render_sidebar()
    
    # Render navbar
    render_navbar()
    
    # Route to appropriate page
    if st.session_state.page == "Dashboard":
        Dashboard.app()
    elif st.session_state.page == "Todo":
        Todo.app()
    elif st.session_state.page == "History":
        History.app()
    elif st.session_state.page == "Profile":
        Profile.app()
    elif st.session_state.page == "Settings":
        Settings.app()
    else:
        st.session_state.page = "Dashboard"
        st.rerun()
    
    # Render footer
    render_footer()
