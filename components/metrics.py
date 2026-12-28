"""
ANTARA - Metrics Component
Vibrant, distinct gradient stat counters and summary indicator badges.
"""
from typing import Dict, Any, Optional
import streamlit as st
from config.constants import COLORS

def render_session_metrics_row(stats: Dict[str, Any]) -> None:
    """
    Renders 4 visually distinct, colorful gradient metric cards across the session.
    """
    total = stats.get("total", 0)
    dominant = stats.get("dominant_overall", "None")
    avg_int = stats.get("average_intensity", 0.0)
    safety_concerns = stats.get("safety_concerns_count", 0)

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(
            f'<div style="background:linear-gradient(135deg, #C65D3B 0%, #D46F4E 100%);border-radius:16px;padding:20px 22px;color:#FFFFFF;box-shadow:0 6px 20px rgba(198,93,59,0.25);">'
            f'<span style="font-size:12px;font-weight:700;opacity:0.90;text-transform:uppercase;letter-spacing:1px;">Total Analyses</span>'
            f'<div style="font-family:\'Space Grotesk\',sans-serif;font-size:36px;font-weight:700;margin-top:6px;color:#FFFFFF;">{total}</div>'
            f'<div style="font-size:12px;opacity:0.85;margin-top:2px;">Logged in session</div>'
            f'</div>',
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            f'<div style="background:linear-gradient(135deg, #E29547 0%, #F0A964 100%);border-radius:16px;padding:20px 22px;color:#2B1D16;box-shadow:0 6px 20px rgba(226,149,71,0.25);">'
            f'<span style="font-size:12px;font-weight:700;opacity:0.90;text-transform:uppercase;letter-spacing:1px;">Dominant Pattern</span>'
            f'<div style="font-family:\'Space Grotesk\',sans-serif;font-size:32px;font-weight:700;margin-top:6px;text-transform:capitalize;color:#2B1D16;">{dominant or "None"}</div>'
            f'<div style="font-size:12px;opacity:0.85;margin-top:2px;">Most frequent signal</div>'
            f'</div>',
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            f'<div style="background:linear-gradient(135deg, #7A9A7E 0%, #91AE95 100%);border-radius:16px;padding:20px 22px;color:#FFFFFF;box-shadow:0 6px 20px rgba(122,154,126,0.25);">'
            f'<span style="font-size:12px;font-weight:700;opacity:0.90;text-transform:uppercase;letter-spacing:1px;">Avg Intensity</span>'
            f'<div style="font-family:\'Space Grotesk\',sans-serif;font-size:36px;font-weight:700;margin-top:6px;color:#FFFFFF;">{round(avg_int * 100, 1)}%</div>'
            f'<div style="font-size:12px;opacity:0.85;margin-top:2px;">Calibrated load</div>'
            f'</div>',
            unsafe_allow_html=True
        )

    with col4:
        safety_gradient = "linear-gradient(135deg, #C65D3B 0%, #A84A2E 100%)" if safety_concerns > 0 else "linear-gradient(135deg, #7A9A7E 0%, #68856C 100%)"
        st.markdown(
            f'<div style="background:{safety_gradient};border-radius:16px;padding:20px 22px;color:#FFFFFF;box-shadow:0 6px 20px rgba(198,93,59,0.25);">'
            f'<span style="font-size:12px;font-weight:700;opacity:0.90;text-transform:uppercase;letter-spacing:1px;">Safety Alerts</span>'
            f'<div style="font-family:\'Space Grotesk\',sans-serif;font-size:36px;font-weight:700;margin-top:6px;color:#FFFFFF;">{safety_concerns}</div>'
            f'<div style="font-size:12px;opacity:0.85;margin-top:2px;">Risk signals flagged</div>'
            f'</div>',
            unsafe_allow_html=True
        )
