"""
ANTARA - Technical Data View Page
Academic audit view for faculty examination, inspection of raw model posterior vectors,
SQLite database records, and dataset schema validation.
"""
import json
import streamlit as st
import pandas as pd

from config.settings import EMOTION_METRICS_PATH, DATASET_METADATA_PATH, DB_PATH
from config.constants import COLORS
from database.db import get_recent_analyses

def render_technical_data_page():
    """Render the technical data view for examination and auditing."""
    st.markdown(
        f"""
        <div style="margin-bottom: 24px;">
            <div style="display: inline-block; background: {COLORS['bg_lavender']}; color: {COLORS['primary']}; padding: 3px 12px; border-radius: 12px; font-size: 12px; font-weight: 700; text-transform: uppercase; margin-bottom: 8px;">
                Viva Examination View
            </div>
            <h1 style="font-size: 34px; margin: 0 0 8px 0; color: {COLORS['text_dark']};">Technical Data & Model Audit</h1>
            <p style="font-size: 15px; color: {COLORS['text_muted']}; margin: 0;">
                Direct inspection of raw posterior vectors, database tables, and model metadata for academic review.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    tab_db, tab_raw_model, tab_export = st.tabs([
        "🗄️ Database Record Inspector",
        "🔬 Raw Probability Vectors",
        "📥 Data Export"
    ])

    with tab_db:
        st.markdown(f"**SQLite Database Path:** `file:///{str(DB_PATH)}`")
        records = get_recent_analyses(limit=50)
        if records:
            display_rows = []
            for r in records:
                display_rows.append({
                    "Record ID": r["id"],
                    "Session ID": r["session_id"],
                    "Timestamp": r["timestamp"],
                    "Predicted Emotion": r["predicted_emotion"],
                    "Dominant Probability": round(r["dominant_score"], 4),
                    "Intensity": round(r.get("intensity_score", 0.0), 3),
                    "Context Theme": r.get("context_theme", "General"),
                    "Safety Level": r.get("safety_level", "Standard"),
                    "Model Name": r.get("model_name", "ANTARA v2.0")
                })
            df = pd.DataFrame(display_rows)
            st.dataframe(df, use_container_width=True, hide_index=True)
        else:
            st.info("No records currently stored in the SQLite database.")

    with tab_raw_model:
        st.markdown("#### Latest Inferred Posterior Probability Distribution")
        latest = st.session_state.get("latest_analysis")
        if latest:
            st.markdown(f"**Input Snippet:** `{latest['input_text'][:80]}...`")
            st.json(latest["all_scores"])
            st.markdown("#### Secondary Signals & Context Metadata")
            st.json({
                "dominant_emotion": latest["predicted_emotion"],
                "secondary_emotions": latest["secondary_emotions"],
                "intensity_score": latest["intensity_score"],
                "context_theme": latest["context_theme"],
                "context_confidence": latest["context_confidence"],
                "safety_tier": latest["safety_level"],
                "model": latest["model_name"]
            })
        else:
            st.info("Run an analysis from the 'Emotion Analysis' page to inspect the live posterior vector.")

    with tab_export:
        st.markdown("#### Export Session Audit Records")
        records = get_recent_analyses(limit=100)
        if records:
            df_export = pd.DataFrame(records)
            csv_data = df_export.to_csv(index=False).encode("utf-8")
            st.download_button(
                label="📥 Download Audit Log as CSV",
                data=csv_data,
                file_name="antara_analysis_audit.csv",
                mime="text/csv",
                key="btn_download_csv"
            )
            json_data = json.dumps(records, indent=2).encode("utf-8")
            st.download_button(
                label="📥 Download Audit Log as JSON",
                data=json_data,
                file_name="antara_analysis_audit.json",
                mime="application/json",
                key="btn_download_json"
            )
        else:
            st.info("No audit records available to export yet.")

# Standalone execution for native Streamlit navigation
if __name__ == "__main__":
    from utils.page_setup import setup_page_environment
    setup_page_environment("Technical Data View")
    render_technical_data_page()
