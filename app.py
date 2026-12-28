"""
ANTARA - Affective Natural-language Technology for Analysis, Response & Assistance
Main Streamlit Application Entrypoint
"""
import sys
from pathlib import Path
import uuid
import streamlit as st

# Ensure project root is in system path for reliable relative imports
ROOT_DIR = Path(__file__).resolve().parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from config.settings import PAGE_TITLE, PAGE_ICON, LAYOUT, INITIAL_SIDEBAR_STATE, STYLES_DIR
from database.db import init_db
from components.sidebar import render_sidebar
from pages.home import render_home_page
from pages.emotion_analysis import render_emotion_analysis_page
from pages.emotion_analytics import render_emotion_analytics_page
from pages.safety_assessment import render_safety_assessment_page
from pages.support_pathways import render_support_pathways_page
from pages.model_evaluation import render_model_evaluation_page
from pages.about import render_about_page
from pages.technical_data import render_technical_data_page

def load_css() -> None:
    """Inject custom design system CSS."""
    css_file = STYLES_DIR / "main.css"
    if css_file.exists():
        with open(str(css_file), "r", encoding="utf-8") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

def init_session() -> None:
    """Initialize session state defaults."""
    if "session_id" not in st.session_state:
        st.session_state["session_id"] = str(uuid.uuid4())
    if "current_page" not in st.session_state:
        st.session_state["current_page"] = "Home"

def main() -> None:
    """Main application loop."""
    # 1. Page Configuration
    st.set_page_config(
        page_title=PAGE_TITLE,
        page_icon=PAGE_ICON,
        layout=LAYOUT,
        initial_sidebar_state=INITIAL_SIDEBAR_STATE
    )

    # 2. Apply Custom CSS Design System
    load_css()

    # 3. Initialize SQLite Database
    init_db()

    # 4. Session State Management
    init_session()

    # 5. Render Branded Sidebar Navigation
    active_page = render_sidebar()

    # 6. Page Routing
    try:
        if active_page in ["Home", "App"]:
            render_home_page()
        elif active_page == "Emotion Analysis":
            render_emotion_analysis_page()
        elif active_page in ["Emotion Analytics", "Analytics"]:
            render_emotion_analytics_page()
        elif active_page == "Safety Assessment":
            render_safety_assessment_page()
        elif active_page == "Support Pathways":
            render_support_pathways_page()
        elif active_page == "Model Evaluation":
            render_model_evaluation_page()
        elif active_page in ["About ANTARA", "About"]:
            render_about_page()
        elif active_page in ["Technical Data View", "Technical Data"]:
            render_technical_data_page()
        else:
            render_home_page()
    except Exception as e:
        st.error(f"An unexpected application error occurred: {str(e)}")
        st.info("Please navigate back using the sidebar or reset the session.")

if __name__ == "__main__":
    main()
