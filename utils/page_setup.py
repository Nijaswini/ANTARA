"""
ANTARA - Page Setup Utility
Ensures page configuration, custom CSS, database initialization, session state,
and sidebar navigation are automatically applied when any page is launched.
"""
import sys
from pathlib import Path
import uuid
import streamlit as st

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from config.settings import PAGE_TITLE, PAGE_ICON, LAYOUT, INITIAL_SIDEBAR_STATE, STYLES_DIR
from database.db import init_db
from components.sidebar import render_sidebar

def setup_page_environment(page_name: str) -> None:
    """
    Initialize standalone execution for Streamlit's native navigation system.
    Guarantees that clicking any page in the right-side / sidebar navigation panel
    executes with full styling, session memory, database connectivity, and sidebar navigation.
    """
    try:
        st.set_page_config(
            page_title=f"{PAGE_TITLE} | {page_name}",
            page_icon=PAGE_ICON,
            layout=LAYOUT,
            initial_sidebar_state=INITIAL_SIDEBAR_STATE
        )
    except Exception:
        # Streamlit set_page_config can only be called once per script run
        pass

    # Inject custom CSS
    css_file = STYLES_DIR / "main.css"
    if css_file.exists():
        with open(str(css_file), "r", encoding="utf-8") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

    # Initialize SQLite database
    init_db()

    # Initialize session
    if "session_id" not in st.session_state:
        st.session_state["session_id"] = str(uuid.uuid4())
    st.session_state["current_page"] = page_name

    # Render branded sidebar
    render_sidebar()
