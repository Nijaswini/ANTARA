"""
ANTARA - Model Evaluation Dashboard
Displays authentic machine learning evaluation metrics, confusion matrices,
per-class performance breakdown, and model card metadata.
"""
import json
import streamlit as st
import pandas as pd

from config.settings import EMOTION_METRICS_PATH, DATASET_METADATA_PATH
from config.constants import COLORS
from components.charts import create_confusion_matrix_heatmap, create_per_class_f1_bar

def render_model_evaluation_page():
    """Render the machine learning performance evaluation dashboard."""
    st.markdown(
        f"""
        <div style="margin-bottom: 24px;">
            <div style="display: inline-block; background: {COLORS['bg_lavender']}; color: {COLORS['primary']}; padding: 3px 12px; border-radius: 12px; font-size: 12px; font-weight: 700; text-transform: uppercase; margin-bottom: 8px;">
                ML Performance Audit
            </div>
            <h1 style="font-size: 34px; margin: 0 0 8px 0; color: {COLORS['text_dark']};">Model Evaluation & Benchmark Diagnostics</h1>
            <p style="font-size: 15px; color: {COLORS['text_muted']}; margin: 0;">
                Empirical test-set evaluation metrics computed on held-out benchmark samples.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    if not EMOTION_METRICS_PATH.exists():
        st.warning("Evaluation metrics file not found. Please run `python -m training.train` to generate benchmark evaluation data.")
        return

    with open(str(EMOTION_METRICS_PATH), "r", encoding="utf-8") as f:
        metrics = json.load(f)

    with open(str(DATASET_METADATA_PATH), "r", encoding="utf-8") as f:
        meta = json.load(f)

    # Key Performance Metrics Row
    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.markdown(
            f"""
            <div style="background:{COLORS['surface']}; border:1px solid {COLORS['border_subtle']}; border-radius:12px; padding:16px 20px; box-shadow:0 2px 8px {COLORS['card_shadow']};">
                <span style="font-size:12px; font-weight:700; color:{COLORS['text_muted']}; text-transform:uppercase;">Overall Accuracy</span>
                <div style="font-family:'Space Grotesk',sans-serif; font-size:32px; font-weight:700; color:{COLORS['primary']}; margin-top:4px;">{metrics['accuracy']*100:.2f}%</div>
                <div style="font-size:12px; color:{COLORS['text_muted']}; margin-top:2px;">12-Class Multiclass</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with m2:
        st.markdown(
            f"""
            <div style="background:{COLORS['surface']}; border:1px solid {COLORS['border_subtle']}; border-radius:12px; padding:16px 20px; box-shadow:0 2px 8px {COLORS['card_shadow']};">
                <span style="font-size:12px; font-weight:700; color:{COLORS['text_muted']}; text-transform:uppercase;">Macro F1-Score</span>
                <div style="font-family:'Space Grotesk',sans-serif; font-size:32px; font-weight:700; color:{COLORS['positive_analytics']}; margin-top:4px;">{metrics['macro_f1']*100:.2f}%</div>
                <div style="font-size:12px; color:{COLORS['text_muted']}; margin-top:2px;">Unweighted Mean</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with m3:
        st.markdown(
            f"""
            <div style="background:{COLORS['surface']}; border:1px solid {COLORS['border_subtle']}; border-radius:12px; padding:16px 20px; box-shadow:0 2px 8px {COLORS['card_shadow']};">
                <span style="font-size:12px; font-weight:700; color:{COLORS['text_muted']}; text-transform:uppercase;">Weighted F1-Score</span>
                <div style="font-family:'Space Grotesk',sans-serif; font-size:32px; font-weight:700; color:{COLORS['accent_amber']}; margin-top:4px;">{metrics['weighted_f1']*100:.2f}%</div>
                <div style="font-size:12px; color:{COLORS['text_muted']}; margin-top:2px;">Support-weighted</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with m4:
        st.markdown(
            f"""
            <div style="background:{COLORS['surface']}; border:1px solid {COLORS['border_subtle']}; border-radius:12px; padding:16px 20px; box-shadow:0 2px 8px {COLORS['card_shadow']};">
                <span style="font-size:12px; font-weight:700; color:{COLORS['text_muted']}; text-transform:uppercase;">Test Samples</span>
                <div style="font-family:'Space Grotesk',sans-serif; font-size:32px; font-weight:700; color:{COLORS['text_dark']}; margin-top:4px;">{metrics['test_samples']}</div>
                <div style="font-size:12px; color:{COLORS['text_muted']}; margin-top:2px;">Held-out 20% split</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("<div style='height: 24px;'></div>", unsafe_allow_html=True)

    # Per-Class F1 Chart
    f1_fig = create_per_class_f1_bar(metrics["classification_report"], metrics["classes"])
    st.plotly_chart(f1_fig, use_container_width=True)

    st.markdown("<div style='height: 16px;'></div>", unsafe_allow_html=True)

    # Confusion Matrix Heatmap
    conf_fig = create_confusion_matrix_heatmap(metrics["confusion_matrix"], metrics["classes"])
    st.plotly_chart(conf_fig, use_container_width=True)

    st.markdown("<div style='height: 24px;'></div>", unsafe_allow_html=True)

    # Full Classification Report Table
    st.markdown(
        f"""
        <h3 style="font-size: 20px; color: {COLORS['text_dark']}; margin-bottom: 12px;">Detailed Classification Report</h3>
        """,
        unsafe_allow_html=True
    )

    report_data = []
    classes = metrics["classes"]
    cr = metrics["classification_report"]
    for cls in classes:
        if cls in cr:
            report_data.append({
                "Affective Class": cls.capitalize(),
                "Precision": f"{cr[cls]['precision']*100:.1f}%",
                "Recall": f"{cr[cls]['recall']*100:.1f}%",
                "F1-Score": f"{cr[cls]['f1-score']*100:.1f}%",
                "Test Support": int(cr[cls]["support"])
            })

    # Summary rows
    if "macro avg" in cr:
        report_data.append({
            "Affective Class": "Macro Average",
            "Precision": f"{cr['macro avg']['precision']*100:.1f}%",
            "Recall": f"{cr['macro avg']['recall']*100:.1f}%",
            "F1-Score": f"{cr['macro avg']['f1-score']*100:.1f}%",
            "Test Support": int(cr['macro avg']['support'])
        })
    if "weighted avg" in cr:
        report_data.append({
            "Affective Class": "Weighted Average",
            "Precision": f"{cr['weighted avg']['precision']*100:.1f}%",
            "Recall": f"{cr['weighted avg']['recall']*100:.1f}%",
            "F1-Score": f"{cr['weighted avg']['f1-score']*100:.1f}%",
            "Test Support": int(cr['weighted avg']['support'])
        })

    df_cr = pd.DataFrame(report_data)
    st.dataframe(df_cr, use_container_width=True, hide_index=True)

    st.markdown("<div style='height: 24px;'></div>", unsafe_allow_html=True)

    # Dataset & Model Architecture Specs Card
    st.markdown(
        f"""
        <div style="
            background: {COLORS['surface']};
            border: 1px solid {COLORS['border_subtle']};
            border-radius: 14px;
            padding: 24px;
            box-shadow: 0 4px 14px {COLORS['card_shadow']};
        ">
            <h3 style="font-size: 19px; color: {COLORS['text_dark']}; margin: 0 0 12px 0;">Model & Dataset Metadata</h3>
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 16px; font-size: 14px;">
                <div>
                    <b>Model Pipeline:</b> {metrics.get('model_name')}<br>
                    <b>Feature Extraction:</b> {metrics.get('model_architecture')}<br>
                    <b>Random Seed:</b> <code>{metrics.get('random_seed')}</code> (Strict Reproducibility)<br>
                    <b>Training Split:</b> {metrics.get('train_samples')} instances (80%)<br>
                    <b>Testing Split:</b> {metrics.get('test_samples')} instances (20%)
                </div>
                <div>
                    <b>Dataset Benchmark:</b> {meta.get('dataset_name')}<br>
                    <b>Primary Sources:</b> {', '.join(meta.get('primary_sources', []))}<br>
                    <b>Taxonomy Count:</b> {metrics.get('num_classes')} Affective Classes<br>
                    <b>Evaluation Date:</b> {metrics.get('training_date')}
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

# Standalone execution for native Streamlit navigation
if __name__ == "__main__":
    from utils.page_setup import setup_page_environment
    setup_page_environment("Model Evaluation")
    render_model_evaluation_page()
