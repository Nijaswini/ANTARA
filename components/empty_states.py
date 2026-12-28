"""
ANTARA - Empty States Component
Presents clean, informative, user-friendly empty states when no records exist.
"""
import streamlit as st
from config.constants import COLORS

def render_empty_state(
    title: str = "No Analysis Records Yet",
    message: str = "Perform your first emotion analysis to generate real-time charts and session metrics.",
    action_label: str = "Go to Emotion Analysis",
    redirect_page: str = "Emotion Analysis"
) -> None:
    """
    Renders an elegant empty state placeholder.
    """
    st.markdown(
        f"""
        <div style="
            text-align: center;
            background: {COLORS['surface']};
            border: 2px dashed {COLORS['border_subtle']};
            border-radius: 16px;
            padding: 48px 32px;
            margin: 24px 0;
            box-shadow: 0 4px 16px {COLORS['card_shadow']};
        ">
            <div style="font-size: 48px; margin-bottom: 12px;">📊</div>
            <h3 style="font-family: 'Space Grotesk', sans-serif; font-size: 22px; color: {COLORS['text_dark']}; margin: 0 0 8px 0;">{title}</h3>
            <p style="font-size: 15px; color: {COLORS['text_muted']}; max-width: 500px; margin: 0 auto 20px auto; line-height: 1.5;">
                {message}
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
    # Action button
    if st.button(action_label, key=f"btn_empty_state_{title[:10]}", use_container_width=False):
        st.session_state["current_page"] = redirect_page
        st.rerun()
