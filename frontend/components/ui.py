
import streamlit as st

# Import the CSS function from the styles folder
from styles.custom_css import get_custom_css


def customize_ui():

    # Apply the custom CSS to the Streamlit application
    st.markdown(
        f"<style>{get_custom_css()}</style>",
        unsafe_allow_html=True
    )

    # Display the application brand header
    st.markdown("""
        <div class="app-header">
            <div class="app-header-icon">🎓</div>
            <div>
                <h2>EduRisk Analytics</h2>
                <p>Student Academic Performance & Risk Monitoring</p>
            </div>
        </div>
    """, unsafe_allow_html=True)
