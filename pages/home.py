"""
ANTARA - Home Page
Vibrant, modern, professional landing experience introducing ANTARA's affective intelligence.
"""
import streamlit as st
from config.constants import PRODUCT_NAME, PRODUCT_FULL_NAME, TAGLINE, COLORS, EMOTION_TAXONOMY
from database.db import get_session_stats

def render_home_page():
    """Render the main ANTARA landing presentation."""
    # Hero Section
    st.markdown(
        f"""
        <div class="antara-hero" style="
            background: linear-gradient(135deg, #FFFDF8 0%, {COLORS['bg_lavender']} 100%);
            border: 2px solid {COLORS['border_subtle']};
            border-radius: 20px;
            padding: 44px 36px;
            margin-bottom: 32px;
            box-shadow: 0 8px 30px rgba(198, 93, 59, 0.08);
        ">
            <div style="display: inline-block; background: {COLORS['primary']}; color: white; padding: 4px 14px; border-radius: 20px; font-size: 13px; font-weight: 700; margin-bottom: 16px; letter-spacing: 1px;">
                AI-POWERED AFFECTIVE INTELLIGENCE PLATFORM
            </div>
            <h1 style="
                font-family: 'Space Grotesk', sans-serif;
                font-size: 46px;
                font-weight: 700;
                color: {COLORS['text_dark']};
                margin: 0 0 10px 0;
                line-height: 1.15;
            ">
                {PRODUCT_NAME}
            </h1>
            <p style="
                font-family: 'Space Grotesk', sans-serif;
                font-size: 20px;
                color: {COLORS['primary']};
                font-weight: 600;
                margin: 0 0 16px 0;
            ">
                {PRODUCT_FULL_NAME}
            </p>
            <p style="
                font-size: 18px;
                color: {COLORS['text_muted']};
                font-style: italic;
                margin: 0 0 24px 0;
                font-weight: 500;
            ">
                “{TAGLINE}”
            </p>
            <p style="
                font-size: 16px;
                color: {COLORS['text_dark']};
                max-width: 820px;
                line-height: 1.6;
                margin: 0 0 28px 0;
            ">
                ANTARA is a natural-language processing and emotional intelligence platform designed to identify,
                quantify, visualize, and interpret affective signals expressed through written language.
                Powered by calibrated machine learning models, ANTARA reveals dominant affective states,
                thematic contexts, and safety-critical patterns with scientific transparency.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Primary CTAs
    col_cta1, col_cta2, col_cta3 = st.columns([1.5, 1.5, 3])
    with col_cta1:
        if st.button("🚀 Analyze Emotion Now", key="home_cta_analyze", type="primary", use_container_width=True):
            st.session_state["current_page"] = "Emotion Analysis"
            st.rerun()
    with col_cta2:
        if st.button("📊 Explore Analytics", key="home_cta_analytics", type="secondary", use_container_width=True):
            st.session_state["current_page"] = "Emotion Analytics"
            st.rerun()

    st.markdown("<div style='height: 28px;'></div>", unsafe_allow_html=True)

    # Platform Feature Pillars
    st.markdown(
        f"""
        <h2 style="font-family: 'Space Grotesk', sans-serif; font-size: 26px; color: {COLORS['text_dark']}; margin-bottom: 20px;">
            Core Platform Capabilities
        </h2>
        """,
        unsafe_allow_html=True
    )

    p1, p2, p3 = st.columns(3)
    with p1:
        st.markdown(
            f"""
            <div style="background:{COLORS['surface']}; border:1px solid {COLORS['border_subtle']}; border-top:5px solid {COLORS['primary']}; border-radius:14px; padding:22px; height: 100%; box-shadow:0 4px 14px {COLORS['card_shadow']};">
                <span style="font-size:32px;">🧠</span>
                <h3 style="font-size:19px; color:{COLORS['text_dark']}; margin:12px 0 8px 0;">Genuine NLP Inference</h3>
                <p style="font-size:14px; color:{COLORS['text_muted']}; line-height:1.5;">
                    Calibrated multi-class classification across 12 affective states using TF-IDF n-grams and balanced multinomial optimization. No hardcoded or fake scores.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with p2:
        st.markdown(
            f"""
            <div style="background:{COLORS['surface']}; border:1px solid {COLORS['border_subtle']}; border-top:5px solid {COLORS['positive_analytics']}; border-radius:14px; padding:22px; height: 100%; box-shadow:0 4px 14px {COLORS['card_shadow']};">
                <span style="font-size:32px;">📈</span>
                <h3 style="font-size:19px; color:{COLORS['text_dark']}; margin:12px 0 8px 0;">Interactive Visualizations</h3>
                <p style="font-size:14px; color:{COLORS['text_muted']}; line-height:1.5;">
                    Plotly-powered affective radar charts, probability donuts, sorted comparative bars, intensity gauges, and session progression timelines.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with p3:
        st.markdown(
            f"""
            <div style="background:{COLORS['surface']}; border:1px solid {COLORS['border_subtle']}; border-top:5px solid {COLORS['emotional_highlight']}; border-radius:14px; padding:22px; height: 100%; box-shadow:0 4px 14px {COLORS['card_shadow']};">
                <span style="font-size:32px;">🛡️</span>
                <h3 style="font-size:19px; color:{COLORS['text_dark']}; margin:12px 0 8px 0;">Dedicated Safety Module</h3>
                <p style="font-size:14px; color:{COLORS['text_muted']}; line-height:1.5;">
                    Independent dual-layer crisis and distress detection separating clinical intent from benign sadness, with direct emergency lifeline linkages.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("<div style='height: 24px;'></div>", unsafe_allow_html=True)

    # Affective Taxonomy Overview
    st.markdown(
        f"""
        <div style="
            background: {COLORS['surface']};
            border: 1px solid {COLORS['border_subtle']};
            border-radius: 16px;
            padding: 24px 28px;
            margin-bottom: 30px;
            box-shadow: 0 4px 16px {COLORS['card_shadow']};
        ">
            <h3 style="font-size: 20px; color: {COLORS['text_dark']}; margin: 0 0 10px 0;">Supported Affective Taxonomy</h3>
            <p style="font-size: 14px; color: {COLORS['text_muted']}; margin-bottom: 16px;">
                ANTARA evaluates 12 scientifically characterized affective classes grounded in gold-standard emotion corpora:
            </p>
            <div style="display: flex; flex-wrap: wrap; gap: 8px;">
                {"".join([f"<span style='background:{COLORS['bg_lavender']}; color:{COLORS['text_dark']}; padding: 6px 14px; border-radius: 20px; font-size: 13px; font-weight: 600; border: 1px solid {COLORS['border_subtle']};'>{emo.capitalize()}</span>" for emo in EMOTION_TAXONOMY])}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Responsible AI Statement
    st.markdown(
        f"""
        <div style="
            background: #FFFDF8;
            border: 1px solid {COLORS['accent_amber']};
            border-radius: 14px;
            padding: 20px 24px;
            margin-bottom: 30px;
        ">
            <h4 style="color: {COLORS['text_dark']}; margin: 0 0 6px 0; font-size: 16px;">⚖️ Responsible AI Notice</h4>
            <p style="font-size: 14px; color: {COLORS['text_muted']}; margin: 0; line-height: 1.5;">
                ANTARA is an academic engineering project engineered for affective natural language analysis and educational research.
                Affective classification and safety indicators <b>do not constitute medical, psychological, or psychiatric diagnoses</b>.
                For urgent emotional distress or mental health crises, please contact certified professional medical resources immediately.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

# Standalone execution for native Streamlit navigation
if __name__ == "__main__":
    from utils.page_setup import setup_page_environment
    setup_page_environment("Home")
    render_home_page()
