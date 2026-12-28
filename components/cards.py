"""
ANTARA - UI Card Components
Modern, vibrant, high-contrast card renderers for affective intelligence and mental wellness.
"""
from typing import Dict, Any, List, Optional
import streamlit as st
from config.constants import COLORS, EMOTION_COLORS, SUPPORT_RESOURCES
from utils.helpers import get_emotion_color, format_percentage, get_safety_badge_meta

def render_dominant_emotion_card(analysis_res: Dict[str, Any]) -> None:
    """
    Renders the primary dominant emotion hero card with intensity badge,
    calibrated probability, and uncertainty communication.
    """
    emotion = analysis_res["predicted_emotion"]
    score = analysis_res["dominant_score"]
    intensity = analysis_res.get("intensity_score", 0.5)
    is_ambivalent = analysis_res.get("is_ambivalent", False)
    uncertainty_note = analysis_res.get("uncertainty_note")
    emo_color = get_emotion_color(emotion) if emotion != "Acute Crisis Distress" else COLORS["emotional_highlight"]

    # Background gradient selection based on emotion type
    if emotion == "Acute Crisis Distress":
        card_bg = "linear-gradient(135deg, #FDF0EA 0%, #FBE5DC 100%)"
        border_accent = COLORS["primary"]
    elif emotion in ["joy", "gratitude", "love"]:
        card_bg = "linear-gradient(135deg, #FFFFFF 0%, #F5FAF6 50%, #ECF4EE 100%)"
        border_accent = COLORS["accent_sage"]
    elif emotion in ["nervousness", "confusion"]:
        card_bg = "linear-gradient(135deg, #FFFFFF 0%, #FDF7F2 60%, #FDE8D8 100%)"
        border_accent = COLORS["primary"]
    elif emotion in ["anger", "frustration"]:
        card_bg = "linear-gradient(135deg, #FFFFFF 0%, #FDF2EE 100%)"
        border_accent = COLORS["primary_hover"]
    else:
        card_bg = f"linear-gradient(135deg, {COLORS['surface']} 0%, {COLORS['bg_lavender']} 100%)"
        border_accent = emo_color

    card_html = (
        f'<div style="background:{card_bg};border:2px solid {COLORS["border_subtle"]};border-left:8px solid {border_accent};border-radius:18px;padding:26px 30px;box-shadow:0 8px 26px rgba(43,29,22,0.08);margin-bottom:24px;">'
        f'<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;flex-wrap:wrap;gap:10px;">'
        f'<span style="font-size:13px;font-weight:700;letter-spacing:1.5px;text-transform:uppercase;color:{COLORS["text_muted"]};">DOMINANT EMOTIONAL SIGNAL</span>'
        f'<span style="background:{border_accent};color:#FFFFFF;font-size:13px;font-weight:700;padding:6px 16px;border-radius:20px;display:inline-block;box-shadow:0 2px 8px rgba(0,0,0,0.12);">Confidence: {format_percentage(score)}</span>'
        f'</div>'
        f'<div style="display:flex;align-items:baseline;gap:18px;flex-wrap:wrap;">'
        f'<h1 style="font-family:\'Space Grotesk\',sans-serif;font-size:40px;font-weight:700;color:{COLORS["text_dark"]};margin:0;text-transform:capitalize;">{emotion}</h1>'
        f'<span style="font-size:16px;color:{COLORS["text_muted"]};font-weight:600;">Affective Intensity: <b style="color:{border_accent};">{round(intensity * 100, 1)}%</b></span>'
        f'</div>'
        f'</div>'
    )
    st.markdown(card_html, unsafe_allow_html=True)

    # Uncertainty Advisory Banner (Requirement 3.9)
    if is_ambivalent and uncertainty_note and emotion != "Acute Crisis Distress":
        banner_html = (
            f'<div style="background:linear-gradient(135deg, #FFFDF8 0%, #FFF8EA 100%);border:1.5px solid {COLORS["accent_amber"]};border-radius:14px;padding:14px 20px;margin-top:-14px;margin-bottom:24px;box-shadow:0 4px 12px rgba(255,200,87,0.12);">'
            f'<div style="display:flex;align-items:center;gap:10px;">'
            f'<span style="font-size:20px;">ℹ️</span>'
            f'<div style="font-size:14px;color:{COLORS["text_dark"]};line-height:1.5;">'
            f'<b>Confidence Calibration Notice:</b> {uncertainty_note}'
            f'</div>'
            f'</div>'
            f'</div>'
        )
        st.markdown(banner_html, unsafe_allow_html=True)

def render_safety_alert_banner(safety_level: str, safety_flags: List[str], recommendation: str) -> None:
    """
    Displays the dedicated safety status card with crisis hotlines when triggered.
    """
    meta = get_safety_badge_meta(safety_level)
    is_crisis = "High-priority" in safety_level
    is_concerning = "Concerning" in safety_level

    border_color = meta["badge_color"]
    bg_color = meta["bg_color"]

    flags_html = ""
    if safety_flags:
        pills = "".join([
            f'<span style="background:{border_color};color:white;padding:4px 12px;border-radius:12px;font-size:12px;font-weight:700;">{f}</span>'
            for f in safety_flags
        ])
        flags_html = f'<div style="margin-top:12px;display:flex;flex-wrap:wrap;gap:8px;">{pills}</div>'

    safety_card = (
        f'<div style="background:{bg_color};border:2px solid {border_color};border-radius:18px;padding:24px 28px;margin-bottom:26px;box-shadow:0 6px 24px rgba(43,29,22,0.10);">'
        f'<div style="display:flex;align-items:center;gap:14px;margin-bottom:10px;">'
        f'<span style="font-size:32px;">{meta["icon"]}</span>'
        f'<div>'
        f'<span style="font-size:12px;font-weight:700;letter-spacing:1.4px;text-transform:uppercase;color:{border_color};">SAFETY ASSESSMENT</span>'
        f'<h3 style="font-size:22px;font-weight:700;color:{COLORS["text_dark"]};margin:2px 0 0 0;">{safety_level}</h3>'
        f'</div>'
        f'</div>'
        f'<p style="font-size:15px;color:{COLORS["text_dark"]};margin:10px 0 0 0;line-height:1.6;font-weight:500;">{recommendation}</p>'
        f'{flags_html}'
        f'</div>'
    )
    st.markdown(safety_card, unsafe_allow_html=True)

    # If Crisis, prominently render verified crisis hotline cards right inside the alert
    if is_crisis or is_concerning:
        st.markdown(
            f'<div style="margin-top:-12px;margin-bottom:24px;"><h4 style="font-size:16px;color:{COLORS["text_dark"]};margin-bottom:12px;">📞 Verified 24/7 Crisis Support Lifelines</h4></div>',
            unsafe_allow_html=True
        )
        c1, c2, c3 = st.columns(3)
        with c1:
            st.markdown(
                f'<div style="background:#FFFFFF;border:1.5px solid {COLORS["primary"]};border-radius:14px;padding:16px;box-shadow:0 4px 14px rgba(198,93,59,0.15);">'
                f'<b style="color:{COLORS["text_dark"]};font-size:15px;">Tele-MANAS (Govt of India)</b>'
                f'<div style="font-family:\'Space Grotesk\';font-size:18px;font-weight:700;color:{COLORS["primary"]};margin:6px 0;">📞 14416 / 1800 891 4416</div>'
                f'<div style="font-size:12px;color:{COLORS["text_muted"]};">Free 24/7 Comprehensive Support in 20+ languages</div>'
                f'</div>',
                unsafe_allow_html=True
            )
        with c2:
            st.markdown(
                f'<div style="background:#FFFFFF;border:1.5px solid {COLORS["accent_sage"]};border-radius:14px;padding:16px;box-shadow:0 4px 14px rgba(122,154,126,0.15);">'
                f'<b style="color:{COLORS["text_dark"]};font-size:15px;">Vandrevala Foundation</b>'
                f'<div style="font-family:\'Space Grotesk\';font-size:18px;font-weight:700;color:{COLORS["accent_sage"]};margin:6px 0;">📞 +91 9999 666 555</div>'
                f'<div style="font-size:12px;color:{COLORS["text_muted"]};">Free 24/7 Confidential Crisis Counseling</div>'
                f'</div>',
                unsafe_allow_html=True
            )
        with c3:
            st.markdown(
                f'<div style="background:#FFFFFF;border:1.5px solid {COLORS["primary_hover"]};border-radius:14px;padding:16px;box-shadow:0 4px 14px rgba(168,74,46,0.15);">'
                f'<b style="color:{COLORS["text_dark"]};font-size:15px;">International Lifeline</b>'
                f'<div style="font-family:\'Space Grotesk\';font-size:18px;font-weight:700;color:{COLORS["primary_hover"]};margin:6px 0;">📞 988 (USA/Global)</div>'
                f'<div style="font-size:12px;color:{COLORS["text_muted"]};">Immediate Crisis and Suicide Prevention</div>'
                f'</div>',
                unsafe_allow_html=True
            )

def render_contextual_card(context_theme: str, interpretation: str, indicators: List[str]) -> None:
    """
    Displays grounded contextual thematic interpretation with warm amber accents.
    """
    indicators_html = ""
    if indicators:
        pills = "".join([
            f'<span style="background:#FFF0D6;color:#9A5B00;padding:3px 10px;border-radius:12px;font-size:12px;font-weight:700;border:1px solid #FFE0A3;">{ind}</span>'
            for ind in indicators[:6]
        ])
        indicators_html = f'<div style="margin-top:12px;display:flex;flex-wrap:wrap;gap:8px;align-items:center;"><b style="font-size:13px;color:{COLORS["text_dark"]};">Contextual Cues:</b> {pills}</div>'

    card_html = (
        f'<div style="background:linear-gradient(135deg, #FFFDF8 0%, #FFF8EA 100%);border:1.5px solid #FCE4B8;border-left:8px solid {COLORS["accent_amber"]};border-radius:18px;padding:24px 28px;margin-bottom:24px;box-shadow:0 6px 20px rgba(255,200,87,0.10);">'
        f'<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;flex-wrap:wrap;gap:8px;">'
        f'<span style="font-size:12px;font-weight:700;letter-spacing:1.2px;text-transform:uppercase;color:#B36B00;">SITUATIONAL CONTEXT</span>'
        f'<span style="background:#FFE8BD;color:#7A4500;padding:4px 14px;border-radius:14px;font-size:13px;font-weight:700;">{context_theme}</span>'
        f'</div>'
        f'<div style="font-size:15px;color:{COLORS["text_dark"]};margin:8px 0 0 0;line-height:1.6;">{interpretation}</div>'
        f'{indicators_html}'
        f'</div>'
    )
    st.markdown(card_html, unsafe_allow_html=True)


def render_supportive_card(support_data: Any) -> None:
    """
    Renders the modern, structured, actionable supportive reflection card.
    Displays empathetic validation, numbered micro-actions, cognitive perspective anchor,
    and follow-up question.
    """
    if isinstance(support_data, dict):
        validation = support_data.get("validation", "")
        actions = support_data.get("action_steps", [])
        anchor = support_data.get("anchor", "")
        question = support_data.get("follow_up_question", "")
        is_crisis = support_data.get("is_crisis", False)
    else:
        validation = str(support_data)
        actions = []
        anchor = ""
        question = ""
        is_crisis = False

    card_bg = "linear-gradient(135deg, #FCFBF8 0%, #FDF7F2 60%, #FDE8D8 100%)"
    border_color = COLORS["primary"]

    actions_html = ""
    if actions:
        items = []
        for i, step in enumerate(actions):
            items.append(
                f'<div style="display:flex;align-items:flex-start;gap:12px;margin-bottom:12px;">'
                f'<span style="background:{COLORS["primary"]};color:#FFFFFF;font-size:13px;font-weight:700;width:24px;height:24px;border-radius:50%;display:flex;align-items:center;justify-content:center;flex-shrink:0;margin-top:2px;">{i+1}</span>'
                f'<div style="font-size:15px;color:{COLORS["text_dark"]};line-height:1.5;">{step}</div>'
                f'</div>'
            )
        actions_html = (
            f'<div style="margin:18px 0 16px 0;">'
            f'<b style="font-size:14px;color:{COLORS["primary"]};letter-spacing:0.8px;text-transform:uppercase;">Try this right now:</b>'
            f'<div style="margin-top:12px;">{"".join(items)}</div>'
            f'</div>'
        )

    anchor_html = (
        f'<div style="font-size:15px;color:{COLORS["text_dark"]};font-weight:600;margin:14px 0 0 0;line-height:1.5;">{anchor}</div>'
    ) if anchor else ""

    question_html = ""
    if question:
        question_html = (
            f'<div style="background:#FFFFFF;border:1.5px dashed {COLORS["border_subtle"]};border-radius:12px;padding:14px 18px;margin-top:16px;display:flex;align-items:center;gap:10px;">'
            f'<span style="font-size:20px;">💬</span>'
            f'<div style="font-size:15px;color:{COLORS["primary"]};font-weight:600;font-style:italic;">{question}</div>'
            f'</div>'
        )

    full_card = (
        f'<div style="background:{card_bg};border:1.5px solid #EAD7C7;border-left:8px solid {border_color};border-radius:18px;padding:26px 30px;margin-bottom:26px;box-shadow:0 8px 24px rgba(198,93,59,0.08);">'
        f'<div style="display:flex;align-items:center;gap:10px;margin-bottom:12px;">'
        f'<span style="font-size:22px;">🌱</span>'
        f'<span style="font-size:12px;font-weight:700;letter-spacing:1.4px;text-transform:uppercase;color:{border_color};">SUPPORTIVE REFLECTION & ACTIONABLE GUIDANCE</span>'
        f'</div>'
        f'<p style="font-size:16px;color:{COLORS["text_dark"]};line-height:1.6;margin:0;font-weight:500;">{validation}</p>'
        f'{actions_html}'
        f'{anchor_html}'
        f'{question_html}'
        f'</div>'
    )
    st.markdown(full_card, unsafe_allow_html=True)

