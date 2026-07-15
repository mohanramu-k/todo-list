"""
Footer component
"""

import streamlit as st

def render_footer():
    """Render footer with app information"""
    
    st.markdown("---")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
            **TaskFlow Pro**  
            v1.0.0
        """)
    
    with col2:
        st.markdown("""
            Made with ❤️  
            For Productivity
        """)
    
    with col3:
        st.markdown("""
            © 2024  
            All Rights Reserved
        """)
