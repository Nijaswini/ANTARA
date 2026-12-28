"""
ANTARA - Sidebar Navigation Component
Custom styled sidebar with brand identity, clear page selection, session tracking, and controls.
Supports both direct page switching and session-state routing for seamless navigation.
"""
from typing import List, Tuple
import streamlit as st
from config.constants import PRODUCT_NAME, PRODUCT_FULL_NAME, TAGLINE, VERSION, COLORS
from database.db import clear_session_history

NAVIGATION_ITEMS: List[Tuple[str, str, str]] = [
    ("Home", "🏠", "Overview & platform highlights"),
    ("Emotion Analysis", "🧡", "Real-time affective inference"),
    ("Emotion Analytics", "📊", "Historical & session trends"),
    ("Safety Assessment", "🛡️", "Crisis detection & protocols"),
    ("Support Pathways", "🌱", "Coping & resource directory"),
    ("Model Evaluation", "🔬", "Accuracy, F1 & Confusion Matrix"),
    ("About ANTARA", "📖", "Research, architecture & ethics"),
    ("Technical Data View", "💻", "Audit log & raw distributions")
]

PAGE_FILE_MAP = {
    "Home": "app.py",
    "Emotion Analysis": "pages/emotion_analysis.py",
    "Emotion Analytics": "pages/analytics.py",
    "Safety Assessment": "pages/safety_assessment.py",
    "Support Pathways": "pages/support_pathways.py",
    "Model Evaluation": "pages/model_evaluation.py",
    "About ANTARA": "pages/about.py",
    "Technical Data View": "pages/technical_data.py"
}

def render_sidebar() -> str:
    """
    Renders the custom branded ANTARA sidebar.
    Returns the currently active page name.
    """
    if "current_page" not in st.session_state:
        st.session_state["current_page"] = "Home"

    with st.sidebar:
        # Brand Header Card
        header_card = (
            f'<div style="background:linear-gradient(135deg, {COLORS["primary"]} 0%, #A84A2E 100%);padding:22px 18px;border-radius:14px;color:#FFFFFF;margin-bottom:24px;box-shadow:0 4px 14px rgba(198,93,59,0.28);">'
            f'<div style="display:flex;align-items:center;gap:10px;">'
            f'<div style="width:38px;height:38px;background:rgba(255,255,255,0.2);border-radius:10px;display:flex;align-items:center;justify-content:center;font-size:22px;">🌱</div>'
            f'<div>'
            f'<h2 style="font-family:\'Space Grotesk\',sans-serif;font-size:22px;font-weight:700;margin:0;letter-spacing:1px;color:#FFFFFF;">{PRODUCT_NAME}</h2>'
            f'<span style="font-size:11px;opacity:0.90;font-weight:500;">v{VERSION} • Affective NLP</span>'
            f'</div>'
            f'</div>'
            f'<p style="font-size:12px;margin:12px 0 0 0;opacity:0.92;line-height:1.4;font-style:italic;">“{TAGLINE}”</p>'
            f'</div>'
        )
        st.markdown(header_card, unsafe_allow_html=True)


        st.markdown(
            f"<p style='font-size: 11px; font-weight: 700; text-transform: uppercase; letter-spacing: 1.2px; color: {COLORS['text_muted']}; margin-bottom: 10px;'>PLATFORM NAVIGATION</p>",
            unsafe_allow_html=True
        )

        # Navigation Buttons with Direct Page Switching
        current = st.session_state.get("current_page", "Home")
        for page_name, icon, subtitle in NAVIGATION_ITEMS:
            # Check if active by exact name or alias
            is_active = (current == page_name) or (page_name == "Emotion Analytics" and current in ["Analytics", "Emotion Analytics"]) or (page_name == "About ANTARA" and current in ["About", "About ANTARA"]) or (page_name == "Home" and current in ["App", "Home"])
            btn_label = f"{icon}  {page_name}"
            btn_type = "primary" if is_active else "secondary"

            if st.button(
                btn_label,
                key=f"sidebar_nav_{page_name.replace(' ', '_')}",
                type=btn_type,
                use_container_width=True
            ):
                st.session_state["current_page"] = page_name
                target_file = PAGE_FILE_MAP.get(page_name)
                if target_file:
                    try:
                        st.switch_page(target_file)
                    except Exception:
                        st.rerun()
                else:
                    st.rerun()

        st.markdown("---")

        # Session & Privacy Utilities
        session_id = st.session_state.get("session_id", "demo-session")
        st.markdown(
            f"""
            <div style="font-size: 12px; color: {COLORS['text_muted']}; margin-bottom: 12px;">
                <b>Session ID:</b> <code>{session_id[:8]}...</code><br>
                <b>Storage:</b> Local SQLite (Privacy-Preserved)
            </div>
            """,
            unsafe_allow_html=True
        )

        if st.button("🗑️ Reset Session History", key="btn_clear_hist", use_container_width=True):
            clear_session_history(session_id)
            st.success("Session history cleared safely!")
            st.rerun()

        footer_html = (
            f'<div style="margin-top:24px;padding-top:16px;border-top:1px solid {COLORS["border_subtle"]};font-size:11px;color:{COLORS["text_muted"]};text-align:center;line-height:1.5;">'
            f'<b>ANTARA Major Project</b><br>'
            f'Affective NLP Intelligence Platform<br>'
            f'Final-Year Evaluation Edition'
            f'</div>'
        )
        st.markdown(footer_html, unsafe_allow_html=True)


    return st.session_state["current_page"]
