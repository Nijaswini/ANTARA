"""
ANTARA - About Project Page
Academic documentation, problem statement, system methodology, viva defense guide, and ethics.
"""
import sys
from pathlib import Path
import streamlit as st

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from config.constants import PRODUCT_NAME, PRODUCT_FULL_NAME, TAGLINE, VERSION, COLORS
from utils.page_setup import setup_page_environment

def render_about_page():
    """Render the academic project documentation and viva defense guide."""
    st.markdown(
        f"""
        <div style="margin-bottom: 24px;">
            <div style="display: inline-block; background: {COLORS['bg_lavender']}; color: {COLORS['primary']}; padding: 4px 14px; border-radius: 12px; font-size: 12px; font-weight: 700; text-transform: uppercase; margin-bottom: 8px;">
                Final-Year Major Project
            </div>
            <h1 style="font-size: 34px; margin: 0 0 8px 0; color: {COLORS['text_dark']};">About {PRODUCT_NAME}</h1>
            <p style="font-size: 16px; color: {COLORS['text_muted']}; margin: 0;">
                {PRODUCT_FULL_NAME} • “{TAGLINE}”
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Project Overview Cards
    c1, c2 = st.columns(2)
    with c1:
        st.markdown(
            f"""
            <div style="background:{COLORS['surface']}; border:1px solid {COLORS['border_subtle']}; border-radius:16px; padding:24px; height: 100%; box-shadow:0 6px 18px {COLORS['card_shadow']};">
                <h3 style="font-size:18px; color:{COLORS['primary']}; margin:0 0 10px 0;">🎯 Problem Statement</h3>
                <p style="font-size:14px; color:{COLORS['text_muted']}; line-height:1.6; margin:0;">
                    Digital text communication lacks non-verbal cues (tone, facial expressions, prosody), making automated affective comprehension difficult.
                    Traditional sentiment analysis collapses emotional complexity into primitive positive/negative polarities, while generic LLM chatbots hallucinate unstructured responses without transparent mathematical calibration.
                    There exists a clear technical need for an explainable, calibrated, multi-class emotional intelligence platform with separate crisis safeguarding.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with c2:
        st.markdown(
            f"""
            <div style="background:{COLORS['surface']}; border:1px solid {COLORS['border_subtle']}; border-radius:16px; padding:24px; height: 100%; box-shadow:0 6px 18px {COLORS['card_shadow']};">
                <h3 style="font-size:18px; color:{COLORS['positive_analytics']}; margin:0 0 10px 0;">💡 Proposed System</h3>
                <p style="font-size:14px; color:{COLORS['text_muted']}; line-height:1.6; margin:0;">
                    ANTARA proposes an integrated affective computing architecture that parses written natural language into a 12-dimensional calibrated probability vector.
                    The platform pairs this with evidence-grounded contextual thematic extraction, continuous intensity spectrum quantification, and an independent dual-layer safety assessment module to provide a complete affective intelligence dashboard.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("<div style='height: 24px;'></div>", unsafe_allow_html=True)

    # System Architecture Pipeline
    st.markdown(
        f"""
        <div style="
            background: {COLORS['surface']};
            border: 1px solid {COLORS['border_subtle']};
            border-radius: 16px;
            padding: 26px;
            box-shadow: 0 6px 18px {COLORS['card_shadow']};
            margin-bottom: 24px;
        ">
            <h3 style="font-size: 20px; color: {COLORS['text_dark']}; margin: 0 0 16px 0;">🏗️ Architectural Pipeline</h3>
            <div style="display: flex; flex-direction: column; gap: 12px; font-size: 14px;">
                <div style="background:{COLORS['bg_lavender']}; padding: 14px 18px; border-radius: 10px;">
                    <b>Layer 1 — Ingestion & Validation:</b> Empty check, length boundaries (1500 char cap), affective punctuation token preservation ([EMPH_EXCL], [EMPH_QMARK]).
                </div>
                <div style="background:{COLORS['bg_lavender']}; padding: 14px 18px; border-radius: 10px;">
                    <b>Layer 2 — NLP Affective Modeling:</b> Sublinear TF-IDF (1-3 n-grams, 10,000 features) + Semantic Affective Priors producing calibrated posterior probabilities across 12 classes.
                </div>
                <div style="background:{COLORS['bg_lavender']}; padding: 14px 18px; border-radius: 10px;">
                    <b>Layer 3 — Dedicated Safety Safeguards:</b> Independent classifier + critical intent pattern matching categorizing inputs into No Signal / Concerning / High-Priority Crisis with immediate hotline integration.
                </div>
                <div style="background:{COLORS['bg_lavender']}; padding: 14px 18px; border-radius: 10px;">
                    <b>Layer 4 — Thematic Context & Support:</b> Evidence-based keyword boundary extraction grounding interpretations in observed tokens without diagnostic claims.
                </div>
                <div style="background:{COLORS['bg_lavender']}; padding: 14px 18px; border-radius: 10px;">
                    <b>Layer 5 — Visualization & Persistence:</b> Interactive Plotly radar, donut, and timeline charts backed by thread-safe SQLite session storage.
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Technology Stack
    st.markdown(
        f"""
        <h3 style="font-size: 20px; color: {COLORS['text_dark']}; margin-bottom: 12px;">Technology Stack</h3>
        """,
        unsafe_allow_html=True
    )

    t1, t2, t3, t4 = st.columns(4)
    with t1:
        st.markdown(f"**Frontend & UI**<br>Streamlit 1.62<br>Custom CSS Design System<br>Space Grotesk & DM Sans", unsafe_allow_html=True)
    with t2:
        st.markdown(f"**Machine Learning**<br>Scikit-Learn 1.9<br>Calibrated Multiclass Logit<br>Sublinear TF-IDF N-grams", unsafe_allow_html=True)
    with t3:
        st.markdown(f"**Visualizations**<br>Plotly Graph Objects 7.1<br>Interactive Radar & Timeline<br>Strict Palette Compliance", unsafe_allow_html=True)
    with t4:
        st.markdown(f"**Persistence & Test**<br>SQLite3 ACID Storage<br>Pytest Testing Suite<br>Python 3.11 Runtime", unsafe_allow_html=True)

    st.markdown("<div style='height: 24px;'></div>", unsafe_allow_html=True)

    # Viva Voce Presentation Talking Points
    with st.expander("🎓 Faculty Viva Voce & Presentation Talking Points", expanded=True):
        st.markdown(
            f"""
            **1. Why use a specialized multi-class NLP pipeline over a generic LLM wrapper?**
            > ANTARA performs real deterministic mathematical inference with calibrated probability vectors ($\sum p_i = 1$). It executes in under 15ms on any standard laptop without external API costs, latency, or unpredictable hallucination.
            
            **2. How does ANTARA separate safety assessment from emotion detection?**
            > Standard emotion models classify expressions of suicidal intent as mere 'Sadness'. ANTARA implements an independent, decoupled safety engine that flags high-priority crisis states and surfaces immediate helpline resources.
            
            **3. How is emotional intensity scientifically computed?**
            > Rather than equating confidence with intensity, ANTARA combines calibrated probability (50%), affective margin over secondary classes (25%), and lexical modifiers like amplifiers and exclamation markers (25%).
            
            **4. How is data leakage prevented during training?**
            > The pipeline utilizes `StratifiedShuffleSplit` with fixed random seed (42), ensuring identical class distributions between training and held-out test splits without overlap.
            """
        )

# Standalone execution for native Streamlit navigation
if __name__ == "__main__":
    setup_page_environment("About ANTARA")
    render_about_page()
