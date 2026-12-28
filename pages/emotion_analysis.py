"""
ANTARA - Emotion Analysis Workbench
Primary interactive interface for real-time natural language affective inference.
"""
from datetime import datetime
import streamlit as st

from config.constants import COLORS, EMOTION_TAXONOMY
from core.inference import run_antara_pipeline
from components.cards import (
    render_dominant_emotion_card,
    render_safety_alert_banner,
    render_contextual_card,
    render_supportive_card
)
from components.charts import (
    create_emotion_comparison_bar,
    create_emotion_donut_chart,
    create_intensity_gauge,
    create_emotion_radar_chart
)
from components.loading import render_processing_indicator
from database.db import get_recent_analyses

def render_emotion_analysis_page():
    """Render the main emotion analysis workbench."""
    st.markdown(
        f"""
        <div style="margin-bottom: 20px;">
            <div style="display: inline-block; background: {COLORS['bg_lavender']}; color: {COLORS['primary']}; padding: 3px 12px; border-radius: 12px; font-size: 12px; font-weight: 700; text-transform: uppercase; margin-bottom: 8px;">
                Affective Workbench
            </div>
            <h1 style="font-size: 34px; margin: 0 0 8px 0; color: {COLORS['text_dark']};">Emotion Analysis</h1>
            <p style="font-size: 15px; color: {COLORS['text_muted']}; margin: 0;">
                Input written language to evaluate emotional patterns, contextual themes, intensity, and safety signals.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Sample Prompts for Quick Testing during Viva / Review
    with st.expander("💡 Quick Preset Scenarios for Evaluation", expanded=False):
        c1, c2, c3, c4 = st.columns(4)
        sample_text = None
        with c1:
            if st.button("🎉 Hackathon Win (Joy)", key="sample_joy", use_container_width=True):
                sample_text = "We won the college hackathon after forty-eight hours of non-stop coding, I am absolutely ecstatic and thrilled!"
        with c2:
            if st.button("📚 Exam Stress (Nervous)", key="sample_nervous", use_container_width=True):
                sample_text = "I have butterflies in my stomach and my hands are shaking before this final semester viva exam tomorrow."
        with c3:
            if st.button("💻 Bug Debugging (Frust.)", key="sample_frust", use_container_width=True):
                sample_text = "I have been debugging this identical segmentation fault for nine hours and nothing works, this is so irritating!"
        with c4:
            if st.button("💔 Grief / Sadness", key="sample_sad", use_container_width=True):
                sample_text = "I feel so empty and alone tonight, like nobody truly understands what I am going through."

    # Text Input Form
    default_input = sample_text or st.session_state.get("current_input_text", "")
    
    with st.form("antara_analysis_form", clear_on_submit=False):
        user_text = st.text_area(
            label="Expressive Text Input",
            value=default_input,
            placeholder="Write what you are feeling, thinking, or experiencing…",
            height=140,
            help="ANTARA will parse affective syntax, lexical valence, and emotional indicators.",
            label_visibility="collapsed"
        )

        col_btn, col_info = st.columns([1.5, 3.5])
        with col_btn:
            submitted = st.form_submit_button(
                "🔮 Analyze Emotion",
                type="primary",
                use_container_width=True
            )
        with col_info:
            char_count = len(user_text) if user_text else 0
            st.markdown(
                f"<div style='font-size: 13px; color: {COLORS['text_muted']}; padding-top: 10px;'>Character count: <b>{char_count}</b> / 1500 max</div>",
                unsafe_allow_html=True
            )

    # Process Analysis on Submit
    if submitted:
        st.session_state["current_input_text"] = user_text
        session_id = st.session_state.get("session_id", "demo-session")

        with render_processing_indicator():
            result = run_antara_pipeline(user_text, session_id=session_id)

        if result.get("status") == "validation_error":
            st.error(f"⚠️ {result.get('error_message')}")
        elif result.get("status") == "success":
            st.session_state["latest_analysis"] = result
            st.success("✅ Analysis successfully completed using ANTARA NLP Engine!")
        else:
            st.error("An unexpected error occurred during processing. Please try again.")

    # Render Results if Available
    latest = st.session_state.get("latest_analysis")
    if latest:
        st.markdown("<div style='height: 20px;'></div>", unsafe_allow_html=True)

        # 1. Safety Banner (Top Priority if Flagged)
        render_safety_alert_banner(
            safety_level=latest["safety_level"],
            safety_flags=latest["safety_flags"],
            recommendation=latest["safety_recommendation"]
        )

        # 2. Dominant Emotion Hero Card
        render_dominant_emotion_card(latest)

        # 3. Supportive Response Card
        # Always prefer the structured dict (support_details) over the plain markdown string.
        # If only the markdown string is available (e.g. older DB record), render it safely
        # via st.markdown instead of passing it to render_supportive_card which expects a dict.
        _support = latest.get("support_details")
        if isinstance(_support, dict) and _support:
            render_supportive_card(_support)
        else:
            # Graceful fallback: render plain markdown text without raw HTML injection
            _md = latest.get("supportive_response", "")
            if _md:
                st.markdown(
                    f"""
                    <div style="background:linear-gradient(135deg,#FFFDF8 0%,#FDF0EA 60%,#FDE8D8 100%);
                                border:1.5px solid {COLORS['border_subtle']};border-left:8px solid {COLORS['positive_analytics']};
                                border-radius:18px;padding:26px 30px;margin-bottom:26px;
                                box-shadow:0 8px 24px rgba(198,93,59,0.08);">
                        <div style="display:flex;align-items:center;gap:10px;margin-bottom:12px;">
                            <span style="font-size:22px;">🌱</span>
                            <span style="font-size:12px;font-weight:700;letter-spacing:1.4px;
                                         text-transform:uppercase;color:{COLORS['positive_analytics']};">
                                SUPPORTIVE REFLECTION &amp; ACTIONABLE GUIDANCE
                            </span>
                        </div>
                        <div style="font-size:15px;color:{COLORS['text_dark']};line-height:1.6;">
                    """,
                    unsafe_allow_html=True
                )
                st.markdown(_md)   # plain markdown — no unsafe_allow_html
                st.markdown("</div></div>", unsafe_allow_html=True)

        # 4. Contextual Interpretation Card
        render_contextual_card(
            context_theme=latest["context_theme"],
            interpretation=latest["context_interpretation"],
            indicators=latest["context_indicators"]
        )

        # 5. Interactive Visualizations Row
        st.markdown(
            f"""
            <h2 style="font-size: 24px; color: {COLORS['text_dark']}; margin: 28px 0 16px 0;">
                Affective Visualizations
            </h2>
            """,
            unsafe_allow_html=True
        )

        v_col1, v_col2 = st.columns(2)
        with v_col1:
            bar_fig = create_emotion_comparison_bar(
                all_scores=latest["all_scores"],
                highlight_emotion=latest["predicted_emotion"]
            )
            st.plotly_chart(bar_fig, use_container_width=True)

        with v_col2:
            gauge_fig = create_intensity_gauge(
                intensity=latest["intensity_score"],
                emotion=latest["predicted_emotion"]
            )
            st.plotly_chart(gauge_fig, use_container_width=True)

        r_col1, r_col2 = st.columns(2)
        with r_col1:
            radar_fig = create_emotion_radar_chart(latest["all_scores"])
            st.plotly_chart(radar_fig, use_container_width=True)

        with r_col2:
            donut_fig = create_emotion_donut_chart(
                data_dict=latest["all_scores"],
                title="Affective Probability Distribution"
            )
            st.plotly_chart(donut_fig, use_container_width=True)

        # 6. Secondary Signals Table
        c_lavender = COLORS['bg_lavender']
        c_surface = COLORS['surface']
        c_border = COLORS['border_subtle']
        c_shadow = COLORS['card_shadow']
        c_dark = COLORS['text_dark']
        c_muted = COLORS['text_muted']

        sec_pills = "".join([
            f"<div style='background:{c_lavender};padding:8px 16px;border-radius:10px;'>"
            f"<span style='font-weight:600;text-transform:capitalize;'>{sec['emotion']}</span>: "
            f"<b>{round(sec['score']*100, 1)}%</b></div>"
            for sec in latest.get("secondary_emotions", [])
        ])
        sec_card = (
            f'<div style="background:{c_surface};border:1px solid {c_border};border-radius:14px;padding:20px;margin-top:16px;box-shadow:0 2px 10px {c_shadow};">'
            f'<h4 style="margin:0 0 10px 0;color:{c_dark};">Secondary Affective Signals</h4>'
            f'<div style="display:flex;gap:16px;flex-wrap:wrap;">{sec_pills}</div>'
            f'<div style="font-size:12px;color:{c_muted};margin-top:10px;">Inference engine: <b>{latest.get("model_name")}</b> | Timestamp: {latest.get("timestamp")}</div>'
            f'</div>'
        )
        st.markdown(sec_card, unsafe_allow_html=True)

    # Recent Analyses in Current Session
    st.markdown("<div style='height: 36px;'></div>", unsafe_allow_html=True)
    st.markdown(f"<h3 style='color: {COLORS['text_dark']};'>Recent Session Log</h3>", unsafe_allow_html=True)

    session_id = st.session_state.get("session_id", "demo-session")
    recent = get_recent_analyses(limit=5, session_id=session_id)
    if recent:
        for r in recent:
            c_surface = COLORS['surface']
            c_border = COLORS['border_subtle']
            c_muted = COLORS['text_muted']
            log_item = (
                f'<div style="background:{c_surface};border:1px solid {c_border};border-radius:10px;padding:12px 16px;margin-bottom:8px;display:flex;justify-content:space-between;align-items:center;font-size:14px;">'
                f'<div><b>{r["predicted_emotion"].capitalize()}</b> ({round(r["dominant_score"]*100, 1)}%) — '
                f'<span style="color:{c_muted};font-style:italic;">“{r["input_snippet"]}”</span></div>'
                f'<span style="font-size:12px;color:{c_muted};">{r["timestamp"]}</span>'
                f'</div>'
            )
            st.markdown(log_item, unsafe_allow_html=True)


    else:
        st.info("No previous analyses recorded in this session yet.")

# Standalone execution for native Streamlit navigation
if __name__ == "__main__":
    from utils.page_setup import setup_page_environment
    setup_page_environment("Emotion Analysis")
    render_emotion_analysis_page()
