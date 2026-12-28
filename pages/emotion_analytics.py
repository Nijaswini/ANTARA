"""
ANTARA - Emotion Analytics Page
Real data-driven session intelligence, progression timelines, and aggregate emotion distributions.
"""
import streamlit as st
import pandas as pd

from config.constants import COLORS, EMOTION_TAXONOMY
from database.db import get_session_stats, get_timeline_data, get_recent_analyses
from components.metrics import render_session_metrics_row
from components.charts import (
    create_emotion_donut_chart,
    create_timeline_chart,
    create_emotion_comparison_bar,
    create_emotion_radar_chart
)
from components.empty_states import render_empty_state

def render_emotion_analytics_page():
    """Render the session analytics and historical dashboard."""
    st.markdown(
        f"""
        <div style="margin-bottom: 24px;">
            <div style="display: inline-block; background: {COLORS['bg_lavender']}; color: {COLORS['positive_analytics']}; padding: 3px 12px; border-radius: 12px; font-size: 12px; font-weight: 700; text-transform: uppercase; margin-bottom: 8px;">
                Session Intelligence
            </div>
            <h1 style="font-size: 34px; margin: 0 0 8px 0; color: {COLORS['text_dark']};">Emotion Analytics</h1>
            <p style="font-size: 15px; color: {COLORS['text_muted']}; margin: 0;">
                Comprehensive aggregate metrics, trajectory progression, and emotional distribution across the current session.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    session_id = st.session_state.get("session_id", "demo-session")
    stats = get_session_stats(session_id=session_id)

    if stats["total"] == 0:
        render_empty_state(
            title="No Session Data Available",
            message="No analyses have been logged in this session yet. Run an emotion analysis from the workbench to generate real-time metrics and charts.",
            action_label="Go to Emotion Analysis",
            redirect_page="Emotion Analysis"
        )
        return

    # Metric Cards Row
    render_session_metrics_row(stats)

    st.markdown("<div style='height: 28px;'></div>", unsafe_allow_html=True)

    # Progression Timeline Chart
    timeline_records = get_timeline_data(session_id=session_id, limit=50)
    if timeline_records:
        timeline_fig = create_timeline_chart(timeline_records)
        st.plotly_chart(timeline_fig, use_container_width=True)

    st.markdown("<div style='height: 16px;'></div>", unsafe_allow_html=True)

    # Aggregate Distribution & Frequency
    c1, c2 = st.columns(2)
    with c1:
        # Donut Chart for historical emotion counts
        donut_fig = create_emotion_donut_chart(
            data_dict=stats["emotion_counts"],
            title="Session Emotion Frequency Breakdown",
            is_percentage=False
        )
        st.plotly_chart(donut_fig, use_container_width=True)

    with c2:
        # Radar Chart of aggregate emotional presence
        all_freq = {tax: float(stats["emotion_counts"].get(tax, 0)) for tax in EMOTION_TAXONOMY}
        radar_fig = create_emotion_radar_chart(all_freq)
        st.plotly_chart(radar_fig, use_container_width=True)

    # Detailed Audit Log Table
    st.markdown(
        f"""
        <h3 style="font-size: 22px; color: {COLORS['text_dark']}; margin: 28px 0 14px 0;">
            Session Analysis Log
        </h3>
        """,
        unsafe_allow_html=True
    )

    analyses = get_recent_analyses(limit=100, session_id=session_id)
    if analyses:
        # Filter by Emotion
        filter_col, search_col = st.columns([1.5, 3])
        with filter_col:
            emotions_present = ["All"] + sorted(list(set(a["predicted_emotion"].capitalize() for a in analyses)))
            selected_filter = st.selectbox("Filter by Emotion", emotions_present)
        with search_col:
            search_query = st.text_input("Search Text Snippet", placeholder="Type keyword...")

        filtered_records = []
        for a in analyses:
            if selected_filter != "All" and a["predicted_emotion"].capitalize() != selected_filter:
                continue
            if search_query and search_query.lower() not in a["input_snippet"].lower():
                continue
            filtered_records.append({
                "ID": a["id"],
                "Timestamp": a["timestamp"],
                "Dominant Emotion": a["predicted_emotion"].capitalize(),
                "Confidence": f"{a['dominant_score']*100:.1f}%",
                "Intensity": f"{a.get('intensity_score', 0.5)*100:.1f}%",
                "Context Theme": a.get("context_theme", "General"),
                "Safety Tier": a.get("safety_level", "Standard"),
                "Snippet": a["input_snippet"]
            })

        df = pd.DataFrame(filtered_records)
        st.dataframe(df, use_container_width=True, hide_index=True)

# Standalone execution for native Streamlit navigation
if __name__ == "__main__":
    from utils.page_setup import setup_page_environment
    setup_page_environment("Emotion Analytics")
    render_emotion_analytics_page()
