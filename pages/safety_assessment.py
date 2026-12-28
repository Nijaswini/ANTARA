"""
ANTARA - Safety Assessment Page
Personalized safety, emotional load check-in, supportive containment,
and verified crisis resources.
Strict Terracotta / Sage / Cream palette (NO BLUE).
"""
from typing import Dict, Any, List, Optional
import streamlit as st
import pandas as pd

from config.constants import COLORS, SAFETY_LEVELS, SUPPORT_RESOURCES
from core.safety_engine import evaluate_safety
from core.contextual_analysis import analyze_context
from database.db import get_safety_summary, get_recent_analyses

# The 12 Specific Domain Micro-Steps & Coping Sentences
COPING_LIBRARY: Dict[str, Dict[str, str]] = {
    "Academic Stress": {
        "step": "Break your work into just one small 10-minute step, and start only with that.",
        "sentence": "Remember that exams and work are tasks you perform, not measures of your worth as a human being.",
        "icon": "📚"
    },
    "Anxiety & Panic": {
        "step": "Breathe in slowly for 4 counts, hold for 4, breathe out for 6, and repeat until your heart feels steadier.",
        "sentence": "This physical surge of adrenaline is temporary and will pass; your body is safe right now.",
        "icon": "🌬️"
    },
    "Sadness & Low Mood": {
        "step": "Do one tiny kind thing for yourself today, even if it's just drinking water and stepping into sunlight.",
        "sentence": "You don't have to force happiness right now; just giving yourself permission to rest is enough.",
        "icon": "🌱"
    },
    "Anger & Frustration": {
        "step": "Pause, unclench your jaw and hands, and take 3 slow breaths before you respond.",
        "sentence": "Your anger is signaling that something felt unfair or blocked; acknowledge it without having to lash out.",
        "icon": "⏸️"
    },
    "Loneliness & Social Connection": {
        "step": "Send one honest message to someone you trust, like \"I was thinking of you, can we talk for a bit?\"",
        "sentence": "Feeling disconnected is an experience you are having right now, not a permanent truth about your belonging.",
        "icon": "💬"
    },
    "Overthinking & Worry": {
        "step": "Write down your worry, then ask, \"Is this something I can act on now, or can I let it wait?\"",
        "sentence": "Thoughts are not predictions or orders; you can notice them and gently let them drift.",
        "icon": "✍️"
    },
    "Sleep & Rest": {
        "step": "Keep your phone away 30 minutes before bed and let your body rest without solving anything tonight.",
        "sentence": "Tonight is for restorative sleep; whatever remains unresolved will be met with fresh eyes tomorrow.",
        "icon": "🌙"
    },
    "Self-Compassion & Confidence": {
        "step": "Talk to yourself the way you would talk to a close friend who is struggling.",
        "sentence": "You are doing the best you can with the emotional resources you have in this moment.",
        "icon": "🤍"
    },
    "Focus & Motivation": {
        "step": "Set a timer for 15 minutes, remove one distraction, and just begin - motivation often comes after starting.",
        "sentence": "Action produces momentum; simply taking the very first micro-step breaks inertia.",
        "icon": "⏱️"
    },
    "Relationships & Communication": {
        "step": "Tell the other person how you felt using \"I felt...\" instead of blaming them with \"You always...\"",
        "sentence": "Clear boundaries spoken with calm honesty build durable, safe connections.",
        "icon": "🤝"
    },
    "Somatic Grounding": {
        "step": "Press your feet firmly on the floor and name 5 things you can see right now to bring your body back to this moment.",
        "sentence": "Feel the solid floor beneath you holding you steady right here in this room.",
        "icon": "🦶"
    },
    "Cognitive Reframing": {
        "step": "Ask yourself, \"What is another kinder and more realistic way to look at this situation?\"",
        "sentence": "A single difficult circumstance does not define your future or your capability.",
        "icon": "🧠"
    }
}

def render_safety_assessment_page():
    """Render the personalized safety assessment and support check-in."""
    st.markdown(
        f"""
        <div style="margin-bottom: 24px;">
            <div style="display: inline-block; background: {COLORS['accent_peach']}; color: {COLORS['primary']}; padding: 4px 14px; border-radius: 12px; font-size: 12px; font-weight: 700; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 8px;">
                Support &amp; Safety Check-In
            </div>
            <h1 style="font-size: 34px; margin: 0 0 8px 0; color: {COLORS['text_dark']};">Personalized Safety &amp; Wellbeing Check-In</h1>
            <p style="font-size: 15px; color: {COLORS['text_muted']}; margin: 0; line-height: 1.5;">
                A confidential, compassionate space to unpack how you are feeling right now and receive a personalized coping roadmap.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Interactive Personal Check-In Form
    with st.container():
        st.markdown(
            f"""
            <div style="
                background: {COLORS['surface']};
                border: 1.5px solid {COLORS['border_subtle']};
                border-radius: 16px;
                padding: 24px 28px;
                margin-bottom: 24px;
                box-shadow: 0 4px 16px {COLORS['card_shadow']};
            ">
                <h3 style="font-size: 20px; color: {COLORS['text_dark']}; margin: 0 0 6px 0;">
                    🌿 Tell Us Where You Are Right Now
                </h3>
                <p style="font-size: 14px; color: {COLORS['text_muted']}; margin: 0 0 16px 0;">
                    Your answers are never stored with personal identity or transmitted externally.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

        with st.form("personal_safety_form", clear_on_submit=False):
            # 1. User Name (Optional)
            col_name, col_safe = st.columns([1.5, 1.5])
            with col_name:
                user_name = st.text_input(
                    "Your name or what you like to be called (optional):",
                    placeholder="e.g. Alex, Sam, or leave empty",
                    key="safety_user_name"
                )

            with col_safe:
                safety_status = st.radio(
                    "Do you feel physically and emotionally safe right now?",
                    ["Yes, I feel safe right now", "I'm unsure / feeling overwhelmed", "No, I do not feel safe right now"],
                    index=0,
                    key="safety_feeling_status"
                )

            # 2. How are you feeling now?
            emotion_primary = st.selectbox(
                "How are you feeling right now?",
                [
                    "Overwhelmed & Stressed",
                    "Anxious / Panicky",
                    "Sad, Empty or Low",
                    "Angry, Irritated or Frustrated",
                    "Lonely or Disconnected",
                    "Exhausted / Unable to Sleep",
                    "Stuck in Overthinking / Racing Thoughts",
                    "Numb, Hopeless or in Severe Pain",
                    "Calm / Reflective"
                ],
                key="safety_emotion_primary"
            )

            # 3. What triggered this?
            trigger_context = st.text_area(
                "What is on your mind or what triggered this feeling?",
                placeholder="Share a few words about what happened (e.g., 'Upcoming exam deadline tomorrow', 'An argument with a friend', 'Work pressure mounting')...",
                height=90,
                key="safety_trigger_text"
            )

            # 4. Intensity 1-10
            intensity_val = st.slider(
                "How intense is this feeling right now? (1 = very mild, 10 = completely overwhelming)",
                min_value=1,
                max_value=10,
                value=5,
                key="safety_intensity_slider"
            )

            # Submit Button
            submit_plan = st.form_submit_button(
                "🌱 Generate My Personal Plan",
                type="primary",
                use_container_width=True
            )

    # Process & Render Personalized Response
    if submit_plan or st.session_state.get("safety_plan_generated"):
        st.session_state["safety_plan_generated"] = True

        name_display = user_name.strip() if user_name.strip() else "Friend"
        is_unsafe = "No" in safety_status
        is_unsure = "unsure" in safety_status
        is_high_intensity = intensity_val >= 8

        # Run backend safety engine on trigger text if provided
        combined_text = f"{emotion_primary}. {trigger_context}"
        engine_eval = evaluate_safety(combined_text)

        # Deep Natural-Language Contextual Analysis on User's Trigger Input
        context_analysis = analyze_context(trigger_context) if trigger_context.strip() else {
            "theme": "General Emotional Experience",
            "confidence": 0.35,
            "indicators": [],
            "cautious_interpretation": "General reflection without distinct external triggers."
        }
        detected_theme = context_analysis.get("theme", "General Emotional Experience")
        context_indicators = context_analysis.get("indicators", [])

        # Priority Intelligent Mapping to the 12 Categories:
        # Analyzes the user's specific trigger text and emotional state
        lower_trigger = trigger_context.lower() if trigger_context else ""
        category_key = "Self-Compassion & Confidence"

        # 1. Acute Sleep & Physical Rest
        if "Exhausted" in emotion_primary or any(w in lower_trigger for w in ["sleep", "insomnia", "awake", "tired", "restless", "nightmare", "can't sleep"]):
            category_key = "Sleep & Rest"
        # 2. Academic & Exam Strain
        elif any(w in lower_trigger for w in ["exam", "test", "viva", "midterm", "finals", "math", "maths", "study", "syllabus", "grades", "failing", "assignment", "semester", "college"]):
            category_key = "Academic Stress"
        # 3. Panic & Rapid Arousal
        elif "Anxious" in emotion_primary or any(w in lower_trigger for w in ["panic", "shaking", "heart racing", "chest", "suffocat", "hyperventilat"]):
            category_key = "Anxiety & Panic"
        # 4. Severe Grief, Sadness & Emptiness
        elif "Sad" in emotion_primary or "Numb" in emotion_primary or any(w in lower_trigger for w in ["sad", "grief", "crying", "lost", "empty", "depressed", "hurts"]):
            category_key = "Sadness & Low Mood"
        # 5. Anger, Injustice & Irritation
        elif "Angry" in emotion_primary or any(w in lower_trigger for w in ["angry", "furious", "mad", "unfair", "betrayed", "fight", "screaming", "rage"]):
            category_key = "Anger & Frustration"
        # 6. Loneliness & Isolation
        elif "Lonely" in emotion_primary or any(w in lower_trigger for w in ["alone", "lonely", "nobody", "isolated", "no friends", "left out", "invisible"]):
            category_key = "Loneliness & Social Connection"
        # 7. Overthinking, Loops & Rumination
        elif "Overthinking" in emotion_primary or any(w in lower_trigger for w in ["overthinking", "worry", "racing thoughts", "what if", "loop", "spiraling"]):
            category_key = "Overthinking & Worry"
        # 8. Interpersonal Relationships & Social Disputes
        elif any(w in lower_trigger for w in ["relationship", "partner", "friend", "boyfriend", "girlfriend", "parents", "argument", "breakup", "trust"]):
            category_key = "Relationships & Communication"
        # 9. Focus, Procrastination & Motivation
        elif any(w in lower_trigger for w in ["focus", "procrastinat", "distract", "lazy", "stuck", "can't start", "deadline", "motivation"]):
            category_key = "Focus & Motivation"
        # 10. Cognitive Distortions & Catastrophizing
        elif any(w in lower_trigger for w in ["worst case", "failure", "never", "always", "ruined", "hate myself", "worthless"]):
            category_key = "Cognitive Reframing"
        # 11. Overwhelming Arousal requiring Physical Reset
        elif intensity_val >= 8 or "Overwhelmed" in emotion_primary:
            category_key = "Somatic Grounding"
        else:
            category_key = "Self-Compassion & Confidence"

        plan_data = COPING_LIBRARY.get(category_key, COPING_LIBRARY["Somatic Grounding"])

        # Dynamically tailor the "Why it makes complete sense" section to the user's exact words
        if lower_trigger.strip():
            # Build an empathetic, context-informed rationale incorporating their exact words
            if "exam" in lower_trigger or "math" in lower_trigger or "test" in lower_trigger or "study" in lower_trigger:
                tailored_rationale = (
                    f"Facing academic evaluation—specifically <i>\"{trigger_context.strip()}\"</i>—naturally triggers the brain's stress circuits. "
                    f"When the fear of failure or the pressure of grades looms, your nervous system responds with fatigue, anxiety, or racing thoughts "
                    f"because you care deeply about doing well. It is completely normal for your body to feel overloaded right before a test."
                )
                tailored_step = f"Regarding your exam concerns: {plan_data['step']} Even a tiny 10-minute focus burst on one formula or concept will calm the anticipatory panic."
            elif "friend" in lower_trigger or "partner" in lower_trigger or "family" in lower_trigger or "relationship" in lower_trigger:
                tailored_rationale = (
                    f"Interpersonal conflicts and emotional uncertainties with people who matter to us—like what you shared: <i>\"{trigger_context.strip()}\"</i>—"
                    f"are among the most emotionally draining experiences we can face. Your reaction reflects natural vulnerability and a desire for safety and trust."
                )
                tailored_step = f"In this relational moment: {plan_data['step']}"
            elif "sleep" in lower_trigger or "tired" in lower_trigger or "exhaust" in lower_trigger:
                tailored_rationale = (
                    f"When your mind is racing with thoughts like <i>\"{trigger_context.strip()}\"</i>, your physical nervous system remains on alert, "
                    f"making restful sleep very difficult. Physical exhaustion combined with emotional stress is one of the most draining combinations a person can experience."
                )
                tailored_step = f"For your rest tonight: {plan_data['step']}"
            elif "work" in lower_trigger or "job" in lower_trigger or "boss" in lower_trigger or "office" in lower_trigger or "deadline" in lower_trigger:
                tailored_rationale = (
                    f"Workplace pressure—especially around <i>\"{trigger_context.strip()}\"</i>—can feel relentless when deadlines pile up and expectations feel impossible. "
                    f"Feeling {emotion_primary.lower()} under this kind of sustained professional demand is your mind signaling that it needs a moment to reset."
                )
                tailored_step = f"For your work situation right now: {plan_data['step']} Start with just the single most urgent item and give yourself permission to defer the rest."
            elif "alone" in lower_trigger or "lonely" in lower_trigger or "nobody" in lower_trigger or "no one" in lower_trigger:
                tailored_rationale = (
                    f"Feeling isolated—as you expressed: <i>\"{trigger_context.strip()}\"</i>—is one of the heaviest emotional burdens a person can carry. "
                    f"Your longing for connection and understanding is deeply human, and reaching out even in a small way is a courageous act."
                )
                tailored_step = f"To ease the isolation you described: {plan_data['step']} Even sending one small message to someone familiar can shift the weight."
            elif "scared" in lower_trigger or "fear" in lower_trigger or "terrified" in lower_trigger or "panic" in lower_trigger or "anxious" in lower_trigger:
                tailored_rationale = (
                    f"The fear and anxiety you described—<i>\"{trigger_context.strip()}\"</i>—activates your body's protective alarm system. "
                    f"Your heart races, your thoughts spiral, because your brain is trying to keep you safe. But right now, in this moment, you are safe."
                )
                tailored_step = f"To calm the anxiety around what you shared: {plan_data['step']} Focus on this one present breath before thinking about what comes next."
            elif "angry" in lower_trigger or "furious" in lower_trigger or "unfair" in lower_trigger or "betrayed" in lower_trigger or "mad" in lower_trigger:
                tailored_rationale = (
                    f"What you shared—<i>\"{trigger_context.strip()}\"</i>—understandably triggers a strong sense of injustice or betrayal. "
                    f"Anger is your mind's way of telling you that a boundary has been crossed, and that feeling is completely valid."
                )
                tailored_step = f"Before reacting to the situation you described: {plan_data['step']} Give yourself 20 minutes of cool-down space before making any decisions."
            else:
                tailored_rationale = (
                    f"What you shared—<i>\"{trigger_context.strip()}\"</i>—carries genuine emotional weight. "
                    f"When external pressures or internal demands build up, feeling {emotion_primary.lower()} is a natural, protective signal from your mind and body "
                    f"telling you that you need space, support, and pacing—not that there is anything broken about you."
                )
                tailored_step = f"Based on what you told us—\"{trigger_context.strip()[:80]}\"—here is your personal next step: {plan_data['step']}"
        else:
            tailored_rationale = (
                f"When demands on your energy, time, or emotional capacity exceed what one person can easily carry, feeling {emotion_primary.lower()} "
                f"is a natural, understandable human response. Your nervous system is signaling that you need care, space, or a pause—not that there is anything wrong with you."
            )
            tailored_step = plan_data['step']

        st.markdown("<div style='height: 12px;'></div>", unsafe_allow_html=True)

        # CRITICAL SAFETY NOTIFICATION IF USER FEELS UNSAFE
        if is_unsafe or "High-priority" in engine_eval["safety_level"]:
            st.markdown(
                f"""
                <div style="
                    background: {COLORS['pale_coral']};
                    border: 2px solid {COLORS['primary']};
                    border-radius: 16px;
                    padding: 24px 28px;
                    margin-bottom: 24px;
                    box-shadow: 0 6px 20px rgba(198,93,59,0.18);
                ">
                    <div style="display: flex; align-items: center; gap: 12px; margin-bottom: 10px;">
                        <span style="font-size: 28px;">🤍</span>
                        <h3 style="font-size: 22px; color: {COLORS['text_dark']}; margin: 0; font-weight: 700;">
                            {name_display}, your life and safety are precious.
                        </h3>
                    </div>
                    <p style="font-size: 15px; color: {COLORS['text_dark']}; line-height: 1.6; margin: 0 0 16px 0;">
                        You mentioned not feeling safe right now. Please know that you do not have to carry this overwhelming weight alone. There are compassionate, trained listeners ready to support you right this second without judgment:
                    </p>
                    <div style="display: flex; gap: 14px; flex-wrap: wrap;">
                        <div style="background: {COLORS['surface']}; border: 1.5px solid {COLORS['primary']}; padding: 12px 18px; border-radius: 12px;">
                            <b style="color: {COLORS['text_dark']}; font-size: 14px;">Tele-MANAS (Free 24/7 Helpline)</b>
                            <div style="font-family: 'Space Grotesk'; font-size: 18px; font-weight: 700; color: {COLORS['primary']};">📞 14416 or 1800-891-4416</div>
                        </div>
                        <div style="background: {COLORS['surface']}; border: 1.5px solid {COLORS['primary']}; padding: 12px 18px; border-radius: 12px;">
                            <b style="color: {COLORS['text_dark']}; font-size: 14px;">Vandrevala Foundation</b>
                            <div style="font-family: 'Space Grotesk'; font-size: 18px; font-weight: 700; color: {COLORS['primary']};">📞 +91 9999 666 555</div>
                        </div>
                        <div style="background: {COLORS['surface']}; border: 1.5px solid {COLORS['primary']}; padding: 12px 18px; border-radius: 12px;">
                            <b style="color: {COLORS['text_dark']}; font-size: 14px;">Emergency Lifeline</b>
                            <div style="font-family: 'Space Grotesk'; font-size: 18px; font-weight: 700; color: {COLORS['primary']};">📞 112 / 988</div>
                        </div>
                    </div>
                    <p style="font-size: 14px; color: {COLORS['text_muted']}; margin: 16px 0 0 0; line-height: 1.5;">
                        Please reach out to one of the numbers above or to a trusted loved one or counselor right now.
                    </p>
                </div>
                """,
                unsafe_allow_html=True
            )

        # PERSONALIZED 5-STEP ROADMAP
        # 1. What you seem to be feeling
        # 2. Why it makes sense
        # 3. 1 Personal Next Step (from 12 categories)
        # 4. Personal Coping Sentence
        # 5. Calm supportive guidance
        roadmap_html = (
            f'<div style="background:{COLORS["surface"]};border:1.5px solid {COLORS["border_subtle"]};'
            f'border-left:8px solid {COLORS["primary"]};border-radius:18px;padding:28px 32px;'
            f'box-shadow:0 8px 24px {COLORS["card_shadow"]};margin-bottom:28px;">'
            f'<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:16px;flex-wrap:wrap;gap:8px;">'
            f'<span style="font-size:13px;font-weight:700;text-transform:uppercase;letter-spacing:1.2px;color:{COLORS["primary"]};">PERSONAL COPING ROADMAP</span>'
            f'<span style="background:{COLORS["accent_peach"]};color:{COLORS["primary"]};font-size:12px;font-weight:700;padding:4px 12px;border-radius:12px;">Intensity {intensity_val}/10 • {category_key}</span>'
            f'</div>'
            f'<h2 style="font-size:26px;color:{COLORS["text_dark"]};margin:0 0 16px 0;">Hi {name_display}, based on what you shared with us:</h2>'
            f'<div style="margin-bottom:18px;">'
            f'<div style="display:flex;align-items:baseline;gap:8px;margin-bottom:4px;">'
            f'<span style="font-size:18px;">🔎</span><b style="font-size:16px;color:{COLORS["text_dark"]};">1. What you seem to be feeling:</b>'
            f'</div>'
            f'<p style="font-size:15px;color:{COLORS["text_muted"]};line-height:1.6;margin:0 0 0 28px;">'
            f'You are experiencing an emotional state of <b>{emotion_primary.lower()}</b>, with an intensity rated at <b>{intensity_val} out of 10</b>. '
            f'{f"You noted particular pressure around: <i>{trigger_context}</i>." if trigger_context else ""}'
            f'</p>'
            f'</div>'
            f'<div style="margin-bottom:18px;">'
            f'<div style="display:flex;align-items:baseline;gap:8px;margin-bottom:4px;">'
            f'<span style="font-size:18px;">💡</span><b style="font-size:16px;color:{COLORS["text_dark"]};">2. Why this makes complete sense:</b>'
            f'</div>'
            f'<p style="font-size:15px;color:{COLORS["text_muted"]};line-height:1.6;margin:0 0 0 28px;">'
            f'{tailored_rationale}'
            f'</p>'
            f'</div>'
            f'<div style="margin-bottom:18px;">'
            f'<div style="display:flex;align-items:baseline;gap:8px;margin-bottom:6px;">'
            f'<span style="font-size:18px;">{plan_data["icon"]}</span><b style="font-size:16px;color:{COLORS["primary"]};">3. Your personal next step ({category_key}):</b>'
            f'</div>'
            f'<div style="background:{COLORS["bg_warm"]};border-left:4px solid {COLORS["primary"]};border-radius:8px;padding:12px 18px;margin-left:28px;font-size:15px;color:{COLORS["text_dark"]};font-weight:600;line-height:1.5;">'
            f'{tailored_step}'
            f'</div>'
            f'</div>'
            f'<div style="margin-bottom:18px;">'
            f'<div style="display:flex;align-items:baseline;gap:8px;margin-bottom:6px;">'
            f'<span style="font-size:18px;">✨</span><b style="font-size:16px;color:{COLORS["text_dark"]};">4. A personal sentence to carry with you:</b>'
            f'</div>'
            f'<div style="background:{COLORS["accent_peach"]};border-radius:10px;padding:14px 20px;margin-left:28px;font-size:15px;color:{COLORS["text_dark"]};font-style:italic;line-height:1.6;">'
            f'“{plan_data["sentence"]}”'
            f'</div>'
            f'</div>'
            f'<div>'
            f'<div style="display:flex;align-items:baseline;gap:8px;margin-bottom:4px;">'
            f'<span style="font-size:18px;">🤝</span><b style="font-size:16px;color:{COLORS["text_dark"]};">5. Gentle Closing Support:</b>'
            f'</div>'
            f'<p style="font-size:15px;color:{COLORS["text_muted"]};line-height:1.6;margin:0 0 0 28px;">'
            f'Remember to be gentle with yourself today, {name_display}. Take things one small moment at a time. If this weight feels heavy to carry alone, confiding in a trusted friend, family member, or professional counselor can provide genuine relief.'
            f'</p>'
            f'</div>'
            f'</div>'
        )
        st.markdown(roadmap_html, unsafe_allow_html=True)

    # Risk Tier Reference Cards
    st.markdown(
        f"""
        <h3 style="font-size: 20px; color: {COLORS['text_dark']}; margin: 24px 0 14px 0;">
            Safety Tier Framework
        </h3>
        """,
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(
            f"""
            <div style="background:{COLORS['surface']}; border:1px solid {COLORS['border_subtle']}; border-top:5px solid {COLORS['accent_sage']}; border-radius:12px; padding:18px; height: 100%;">
                <span style="font-size:24px;">🛡️</span>
                <h4 style="font-size:16px; margin:8px 0 4px 0; color:{COLORS['text_dark']};">Standard Baseline</h4>
                <div style="font-size:13px; font-weight:600; color:{COLORS['accent_sage']};">No clear safety signal</div>
                <p style="font-size:13px; color:{COLORS['text_muted']}; margin-top:8px; line-height:1.4;">
                    Normal emotional expression, daily stress, work fatigue, or interpersonal strain without danger markers.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            f"""
            <div style="background:{COLORS['surface']}; border:1px solid {COLORS['border_subtle']}; border-top:5px solid {COLORS['accent_amber']}; border-radius:12px; padding:18px; height: 100%;">
                <span style="font-size:24px;">⚠️</span>
                <h4 style="font-size:16px; margin:8px 0 4px 0; color:{COLORS['text_dark']};">Concerning Signal</h4>
                <div style="font-size:13px; font-weight:600; color:{COLORS['accent_amber']};">Elevated Distress Marker</div>
                <p style="font-size:13px; color:{COLORS['text_muted']}; margin-top:8px; line-height:1.4;">
                    Prolonged hopelessness, passive isolation, profound worthlessness, or severe depressive language.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            f"""
            <div style="background:{COLORS['surface']}; border:1px solid {COLORS['border_subtle']}; border-top:5px solid {COLORS['primary']}; border-radius:12px; padding:18px; height: 100%;">
                <span style="font-size:24px;">🚨</span>
                <h4 style="font-size:16px; margin:8px 0 4px 0; color:{COLORS['text_dark']};">High-Priority Crisis</h4>
                <div style="font-size:13px; font-weight:600; color:{COLORS['primary']};">Immediate Risk Signal</div>
                <p style="font-size:13px; color:{COLORS['text_muted']}; margin-top:8px; line-height:1.4;">
                    Active self-harm statements, explicit suicidal ideation, or declarations of immediate physical danger.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("<div style='height: 24px;'></div>", unsafe_allow_html=True)

    # Emergency Hotlines Directory
    st.markdown(
        f"""
        <h3 style="font-size: 20px; color: {COLORS['text_dark']}; margin-bottom: 14px;">
            Verified 24/7 Confidential Crisis Hotlines
        </h3>
        """,
        unsafe_allow_html=True
    )

    for res in SUPPORT_RESOURCES:
        st.markdown(
            f"""
            <div style="
                background: {COLORS['surface']};
                border: 1px solid {COLORS['border_subtle']};
                border-left: 6px solid {COLORS['primary']};
                border-radius: 12px;
                padding: 16px 20px;
                margin-bottom: 12px;
                box-shadow: 0 2px 8px {COLORS['card_shadow']};
            ">
                <div style="display: flex; justify-content: space-between; align-items: baseline; flex-wrap: wrap; gap: 8px;">
                    <h4 style="font-size: 17px; margin: 0; color: {COLORS['text_dark']};">{res['name']}</h4>
                    <span style="background: {COLORS['accent_peach']}; color: {COLORS['primary']}; padding: 3px 10px; border-radius: 12px; font-size: 12px; font-weight: 700;">{res['type']}</span>
                </div>
                <div style="font-family: 'Space Grotesk', sans-serif; font-size: 20px; font-weight: 700; color: {COLORS['primary']}; margin: 6px 0;">
                    📞 {res['number']}
                </div>
                <p style="font-size: 14px; color: {COLORS['text_muted']}; margin: 4px 0 0 0; line-height: 1.4;">
                    {res['description']} • <b>Availability:</b> {res['availability']}
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

# Standalone execution for native Streamlit navigation
if __name__ == "__main__":
    from utils.page_setup import setup_page_environment
    setup_page_environment("Safety Assessment")
    render_safety_assessment_page()

