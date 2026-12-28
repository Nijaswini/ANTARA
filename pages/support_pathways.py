"""
ANTARA - Support Pathways Advanced Studio
Evidence-based psychological coping strategies, dynamic pathway generation,
interactive somatic breath pacer, cognitive reframing studio, and feedback resonance.
Strict palette compliance (Warm Terracotta #C65D3B, Sage Green #7A9A7E, Soft Peach #FDE8D8, Warm Cream #FFF8F0).
ZERO BLUE SHADES.
"""
from typing import Dict, Any, List, Optional
import streamlit as st
import streamlit.components.v1 as components
from config.constants import COLORS, SUPPORT_RESOURCES
from core.contextual_analysis import analyze_context

# The 12 Foundational Categories with 1 Verified Actionable Sentence Each
SUPPORT_PATHWAYS_12: List[Dict[str, str]] = [
    {
        "id": "somatic",
        "title": "Somatic Grounding",
        "icon": "🦶",
        "sentence": "Press your feet firmly on the floor and name 5 things you can see right now to bring your body back to this moment.",
        "badge": "Body & Presence",
        "domain": "Body / Nervous System",
        "time": "Under 2 mins"
    },
    {
        "id": "cognitive",
        "title": "Cognitive Reframing",
        "icon": "🧠",
        "sentence": "Ask yourself, \"What is another kinder and more realistic way to look at this situation?\"",
        "badge": "Mindset Shift",
        "domain": "Mind / Cognitive Overload",
        "time": "5 mins"
    },
    {
        "id": "academic",
        "title": "Academic Stress",
        "icon": "📚",
        "sentence": "Break your work into just one small 10-minute step, and start only with that.",
        "badge": "Study & Work",
        "domain": "Mind / Cognitive Overload",
        "time": "5 mins"
    },
    {
        "id": "anxiety",
        "title": "Anxiety & Panic",
        "icon": "🌬️",
        "sentence": "Breathe in slowly for 4 counts, hold for 4, breathe out for 6, and repeat until your heart feels steadier.",
        "badge": "Calm Nervous System",
        "domain": "Body / Nervous System",
        "time": "Under 2 mins"
    },
    {
        "id": "sadness",
        "title": "Sadness & Low Mood",
        "icon": "🌱",
        "sentence": "Do one tiny kind thing for yourself today, even if it's just drinking water and stepping into sunlight.",
        "badge": "Gentle Self-Care",
        "domain": "Social & Relational",
        "time": "Under 2 mins"
    },
    {
        "id": "anger",
        "title": "Anger & Frustration",
        "icon": "⏸️",
        "sentence": "Pause, unclench your jaw and hands, and take 3 slow breaths before you respond.",
        "badge": "De-Escalation",
        "domain": "Body / Nervous System",
        "time": "Under 2 mins"
    },
    {
        "id": "loneliness",
        "title": "Loneliness & Social Connection",
        "icon": "💬",
        "sentence": "Send one honest message to someone you trust, like \"I was thinking of you, can we talk for a bit?\"",
        "badge": "Outreach & Belonging",
        "domain": "Social & Relational",
        "time": "5 mins"
    },
    {
        "id": "overthinking",
        "title": "Overthinking & Worry",
        "icon": "✍️",
        "sentence": "Write down your worry, then ask, \"Is this something I can act on now, or can I let it wait?\"",
        "badge": "Clarity & Release",
        "domain": "Mind / Cognitive Overload",
        "time": "5 mins"
    },
    {
        "id": "sleep",
        "title": "Sleep & Rest",
        "icon": "🌙",
        "sentence": "Keep your phone away 30 minutes before bed and let your body rest without solving anything tonight.",
        "badge": "Evening Recovery",
        "domain": "Evening / Bedtime",
        "time": "Evening / Bedtime"
    },
    {
        "id": "compassion",
        "title": "Self-Compassion & Confidence",
        "icon": "🤍",
        "sentence": "Talk to yourself the way you would talk to a close friend who is struggling.",
        "badge": "Inner Kindness",
        "domain": "Social & Relational",
        "time": "Under 2 mins"
    },
    {
        "id": "focus",
        "title": "Focus & Motivation",
        "icon": "⏱️",
        "sentence": "Set a timer for 15 minutes, remove one distraction, and just begin - motivation often comes after starting.",
        "badge": "Action Catalyst",
        "domain": "Mind / Cognitive Overload",
        "time": "5 mins"
    },
    {
        "id": "relationships",
        "title": "Relationships & Communication",
        "icon": "🤝",
        "sentence": "Tell the other person how you felt using \"I felt...\" instead of blaming them with \"You always...\"",
        "badge": "Healthy Dialogue",
        "domain": "Social & Relational",
        "time": "5 mins"
    }
]

def render_support_pathways_page():
    """Render the advanced adaptive Support Pathways Studio."""
    # Top Header Banner
    st.markdown(
        f"""
        <div style="margin-bottom: 24px;">
            <div style="display: inline-block; background: {COLORS['accent_peach']}; color: {COLORS['primary']}; padding: 4px 14px; border-radius: 12px; font-size: 12px; font-weight: 700; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 8px;">
                Affective Intervention Studio
            </div>
            <h1 style="font-size: 34px; margin: 0 0 8px 0; color: {COLORS['text_dark']};">Support Pathways &amp; Coping Studio</h1>
            <p style="font-size: 15px; color: {COLORS['text_muted']}; margin: 0; line-height: 1.5;">
                Adaptive, context-aware affective coping tools: generate customized multi-phase action pathways, practice live somatic breathing, or defuse unhelpful thoughts.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Main Navigation Tabs for Pathways Experience
    tab_overview, tab_generator, tab_breathing, tab_reframe = st.tabs([
        "📚 12 Core Pathways",
        "✨ Dynamic Pathway Generator",
        "🌬️ Somatic Breath Pacer",
        "🧠 Cognitive Reframing Studio"
    ])

    # =========================================================================
    # TAB 1: 12 Core Foundational Pathways with Multi-Dimensional Filtering
    # =========================================================================
    with tab_overview:
        st.markdown(
            f"""
            <div style="background:{COLORS['surface']};border:1.5px solid {COLORS['border_subtle']};border-radius:14px;padding:18px 22px;margin-bottom:20px;box-shadow:0 2px 10px {COLORS['card_shadow']};">
                <h3 style="font-size:18px;color:{COLORS['text_dark']};margin:0 0 6px 0;">Foundational Coping Directory</h3>
                <p style="font-size:14px;color:{COLORS['text_muted']};margin:0;line-height:1.5;">
                    Filter by biological domain or available time to find the exact micro-action for your current state.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

        # Multi-dimensional filter row
        f_col1, f_col2, f_col3 = st.columns([1.5, 1.5, 2])
        with f_col1:
            domain_filter = st.selectbox(
                "Filter by Domain:",
                ["All Domains", "Body / Nervous System", "Mind / Cognitive Overload", "Social & Relational", "Evening / Bedtime"],
                key="sp_filter_domain"
            )
        with f_col2:
            time_filter = st.selectbox(
                "Available Time:",
                ["All Durations", "Under 2 mins", "5 mins", "Evening / Bedtime"],
                key="sp_filter_time"
            )
        with f_col3:
            search_query = st.text_input(
                "Search keyword:",
                placeholder="e.g. panic, exam, sleep, worry, feet...",
                key="sp_search_input"
            )

        # Filter items
        query_str = (search_query or "").strip().lower()
        filtered = []
        for p in SUPPORT_PATHWAYS_12:
            match_domain = (domain_filter == "All Domains") or (p["domain"] == domain_filter)
            match_time = (time_filter == "All Durations") or (p["time"] == time_filter)
            match_query = (not query_str) or (query_str in p["title"].lower()) or (query_str in p["sentence"].lower()) or (query_str in p["badge"].lower())
            if match_domain and match_time and match_query:
                filtered.append(p)

        st.markdown(f"<div style='font-size: 13px; color: {COLORS['text_muted']}; margin: 12px 0 16px 0;'>Showing <b>{len(filtered)}</b> of 12 pathways</div>", unsafe_allow_html=True)

        # 2-column Grid of Cards
        for i in range(0, len(filtered), 2):
            col_a, col_b = st.columns(2)
            row_items = filtered[i:i+2]
            for col, item in zip([col_a, col_b], row_items):
                with col:
                    st.markdown(
                        f"""
                        <div style="
                            background: {COLORS['surface']};
                            border: 1.5px solid {COLORS['border_subtle']};
                            border-left: 6px solid {COLORS['primary']};
                            border-radius: 14px;
                            padding: 20px 22px;
                            margin-bottom: 18px;
                            box-shadow: 0 4px 14px {COLORS['card_shadow']};
                            min-height: 155px;
                            display: flex;
                            flex-direction: column;
                            justify-content: space-between;
                        ">
                            <div>
                                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px; flex-wrap: wrap; gap: 6px;">
                                    <div style="display: flex; align-items: center; gap: 8px;">
                                        <span style="font-size: 24px;">{item['icon']}</span>
                                        <h3 style="font-size: 17px; font-weight: 700; color: {COLORS['text_dark']}; margin: 0;">
                                            {item['title']}
                                        </h3>
                                    </div>
                                    <span style="
                                        background: {COLORS['accent_peach']};
                                        color: {COLORS['primary']};
                                        font-size: 11px;
                                        font-weight: 700;
                                        padding: 3px 10px;
                                        border-radius: 12px;
                                    ">
                                        ⏱️ {item['time']}
                                    </span>
                                </div>
                                <p style="
                                    font-size: 15px;
                                    color: {COLORS['text_dark']};
                                    line-height: 1.6;
                                    margin: 8px 0 0 0;
                                ">
                                    {item['sentence']}
                                </p>
                            </div>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

    # =========================================================================
    # TAB 2: Dynamic Pathway Generator (Context-Adaptive Multi-Phase AI Plan)
    # =========================================================================
    with tab_generator:
        st.markdown(
            f"""
            <div style="background:{COLORS['surface']};border:1.5px solid {COLORS['border_subtle']};border-radius:14px;padding:22px 26px;margin-bottom:20px;box-shadow:0 4px 16px {COLORS['card_shadow']};">
                <h3 style="font-size:20px;color:{COLORS['text_dark']};margin:0 0 6px 0;">✨ Adaptive Pathway Synthesizer</h3>
                <p style="font-size:14px;color:{COLORS['text_muted']};margin:0;line-height:1.5;">
                    Rather than a static sentence, ANTARA generates a customized 3-phase micro-action sequence tailored specifically to your emotional context and available time.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

        with st.form("custom_pathway_form"):
            g_col1, g_col2 = st.columns([2, 1])
            with g_col1:
                # Option to prefill from latest session analysis
                latest_text = ""
                if "latest_analysis" in st.session_state and st.session_state["latest_analysis"]:
                    latest_text = st.session_state["latest_analysis"].get("input_text", "")

                user_situation = st.text_area(
                    "Describe what is happening right now:",
                    value=latest_text,
                    placeholder="e.g. 'I have a high-stakes viva tomorrow at 9 AM and I feel paralyzed with anxiety about failing the technical questions'...",
                    height=90,
                    key="gen_situation_input"
                )
            with g_col2:
                time_avail = st.radio(
                    "Available Time Window:",
                    ["2-Minute Quick Reset", "5-Minute Guided De-escalation", "15-Minute Recovery Session"],
                    index=1,
                    key="gen_time_radio"
                )
                target_focus = st.selectbox(
                    "Target Outcome:",
                    ["Calm Racing Heart & Panic", "Clear Mental Fog & Begin", "Stop Overthinking & Reframe", "Gentle Self-Compassion"],
                    key="gen_outcome_select"
                )

            submit_gen = st.form_submit_button("🌱 Generate My Adaptive Pathway", type="primary", use_container_width=True)

        if submit_gen or st.session_state.get("adaptive_pathway_generated"):
            st.session_state["adaptive_pathway_generated"] = True
            
            situation_text = user_situation.strip() if user_situation else "Feeling overwhelmed and unsure where to start"
            ctx = analyze_context(situation_text)
            theme = ctx.get("theme", "General Stress & Strain")
            lower_sit = situation_text.lower()

            # Synthesize Phase 1: Physiological Reset (0-1 min)
            if any(w in lower_sit for w in ["heart", "panic", "shaking", "breathe", "chest", "scared"]):
                phase1_title = "Physiological Sigh (Downregulate Arousal)"
                phase1_desc = "Take two quick sniffs in through your nose, then one long, slow, unhurried exhale through your mouth. Repeat 3 times to immediately lower heart rate."
            elif any(w in lower_sit for w in ["sleep", "night", "tired", "insomnia"]):
                phase1_title = "Progressive Physical Release"
                phase1_desc = "Drop your shoulders away from your ears, unclench your jaw, and let your hands lie completely open on your lap for 60 seconds."
            else:
                phase1_title = "Somatic Floor Grounding"
                phase1_desc = "Place both feet firmly on the floor. Feel the solid weight under you and name 3 physical textures within your reach right now."

            # Synthesize Phase 2: Cognitive De-escalation (1-3 min)
            if any(w in lower_sit for w in ["exam", "viva", "test", "math", "study", "deadline", "fail"]):
                phase2_title = "Catastrophic Decoupling"
                phase2_desc = f"Notice the sentence in your mind: <i>\"{situation_text}\"</i>. Say to yourself: 'This is a single academic challenge I am preparing for, not a verdict on my intelligence or my future.'"
            elif any(w in lower_sit for w in ["friend", "relationship", "betray", "argument", "alone"]):
                phase2_title = "Boundary & Self-Validation"
                phase2_desc = "Acknowledge the hurt without immediately reacting. You are allowed to take 2 hours of space before sending any message."
            else:
                phase2_title = "Reality & Kindness Anchoring"
                phase2_desc = "Ask yourself: 'What would a grounded mentor tell me to focus on for the next 15 minutes, ignoring everything else?'"

            # Synthesize Phase 3: Immediate Micro-Action (3-5 min)
            if any(w in lower_sit for w in ["exam", "viva", "code", "work", "study", "deadline"]):
                phase3_title = "The 5-Minute Micro-Start"
                phase3_desc = "Do not try to study the whole syllabus. Open one page, pick ONE concept or formula, set a timer for 10 minutes, and write down 2 bullet points."
            elif any(w in lower_sit for w in ["sleep", "bed"]):
                phase3_title = "Digital Boundary Reset"
                phase3_desc = "Place your phone in another room or face-down across the room. Drink half a glass of warm water and lie down with zero obligation to solve anything tonight."
            else:
                phase3_title = "Single Immediate Controllable"
                phase3_desc = "Identify the one tiny task in front of you that takes less than 3 minutes (drink water, wash your face, write one line) and do only that."

            # Render Pathway Card
            pathway_html = (
                f'<div style="background:{COLORS["surface"]};border:1.5px solid {COLORS["border_subtle"]};border-left:8px solid {COLORS["primary"]};border-radius:18px;padding:26px 30px;box-shadow:0 6px 20px {COLORS["card_shadow"]};margin-top:20px;">'
                f'<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:14px;flex-wrap:wrap;gap:8px;">'
                f'<span style="font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:1px;color:{COLORS["primary"]};">ADAPTIVE 3-PHASE INTERVENTION</span>'
                f'<span style="background:{COLORS["accent_peach"]};color:{COLORS["primary"]};font-size:12px;font-weight:700;padding:4px 12px;border-radius:12px;">{theme} • {time_avail}</span>'
                f'</div>'
                f'<h3 style="font-size:22px;color:{COLORS["text_dark"]};margin:0 0 16px 0;">Your Tailored Coping Sequence</h3>'
                # Phase 1
                f'<div style="background:{COLORS["bg_warm"]};border-radius:12px;padding:16px 20px;margin-bottom:14px;border-left:4px solid {COLORS["accent_sage"]};">'
                f'<div style="display:flex;align-items:center;gap:8px;margin-bottom:4px;">'
                f'<span style="font-size:16px;">🌿</span><b style="color:{COLORS["text_dark"]};font-size:15px;">Phase 1: Body Reset (Minute 0–1) — {phase1_title}</b>'
                f'</div>'
                f'<div style="font-size:14px;color:{COLORS["text_muted"]};line-height:1.5;margin-left:26px;">{phase1_desc}</div>'
                f'</div>'
                # Phase 2
                f'<div style="background:{COLORS["bg_warm"]};border-radius:12px;padding:16px 20px;margin-bottom:14px;border-left:4px solid {COLORS["primary"]};">'
                f'<div style="display:flex;align-items:center;gap:8px;margin-bottom:4px;">'
                f'<span style="font-size:16px;">🧠</span><b style="color:{COLORS["text_dark"]};font-size:15px;">Phase 2: Mindset Reframe (Minute 1–3) — {phase2_title}</b>'
                f'</div>'
                f'<div style="font-size:14px;color:{COLORS["text_muted"]};line-height:1.5;margin-left:26px;">{phase2_desc}</div>'
                f'</div>'
                # Phase 3
                f'<div style="background:{COLORS["bg_warm"]};border-radius:12px;padding:16px 20px;border-left:4px solid {COLORS["accent_amber"]};">'
                f'<div style="display:flex;align-items:center;gap:8px;margin-bottom:4px;">'
                f'<span style="font-size:16px;">🎯</span><b style="color:{COLORS["text_dark"]};font-size:15px;">Phase 3: Targeted Micro-Action — {phase3_title}</b>'
                f'</div>'
                f'<div style="font-size:14px;color:{COLORS["text_muted"]};line-height:1.5;margin-left:26px;">{phase3_desc}</div>'
                f'</div>'
                f'</div>'
            )
            st.markdown(pathway_html, unsafe_allow_html=True)

            # Feedback Loop
            st.markdown("<div style='height: 12px;'></div>", unsafe_allow_html=True)
            fb_col1, fb_col2, fb_col3 = st.columns([1.5, 1.5, 2])
            with fb_col1:
                if st.button("🌱 Feeling Calmer", key="fb_calm", use_container_width=True):
                    st.success("Wonderful. Carry this steady pace into your next step.")
            with fb_col2:
                if st.button("🔄 Still Anxious", key="fb_anx", use_container_width=True):
                    st.info("When cognitive steps feel hard, switch to the Somatic Breath Pacer tab to regulate your body first.")
            with fb_col3:
                if st.button("💬 Need External Listener", key="fb_help", use_container_width=True):
                    st.warning("Tele-MANAS is free 24/7 across India: Call 14416 or 1800-891-4416.")

    # =========================================================================
    # TAB 3: Interactive Somatic Breath Pacer (Live Visual Bubble)
    # =========================================================================
    with tab_breathing:
        st.markdown(
            f"""
            <div style="background:{COLORS['surface']};border:1.5px solid {COLORS['border_subtle']};border-radius:14px;padding:22px 26px;margin-bottom:20px;box-shadow:0 4px 16px {COLORS['card_shadow']};">
                <h3 style="font-size:20px;color:{COLORS['text_dark']};margin:0 0 6px 0;">🌬️ Guided Autonomic Breath Pacer</h3>
                <p style="font-size:14px;color:{COLORS['text_muted']};margin:0;line-height:1.5;">
                    Follow the expanding and contracting terracotta circle. Extended exhalations directly stimulate the vagus nerve, slowing elevated heart rates within 60 seconds.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

        # Embedded Clean CSS Animated Pacer (HTML/JS widget)
        pacer_html = f"""
        <!DOCTYPE html>
        <html>
        <head>
        <style>
            body {{
                margin: 0;
                padding: 0;
                display: flex;
                flex-direction: column;
                align-items: center;
                justify-content: center;
                font-family: 'DM Sans', -apple-system, sans-serif;
                background-color: {COLORS['bg_warm']};
            }}
            .pacer-container {{
                width: 100%;
                max-width: 460px;
                background: #FFFFFF;
                border: 1.5px solid {COLORS['border_subtle']};
                border-radius: 20px;
                padding: 30px;
                text-align: center;
                box-shadow: 0 4px 20px rgba(43, 29, 22, 0.06);
            }}
            .circle-wrapper {{
                height: 220px;
                display: flex;
                align-items: center;
                justify-content: center;
                margin: 15px 0;
            }}
            .breathe-circle {{
                width: 80px;
                height: 80px;
                background: radial-gradient(circle, #E2805A 0%, {COLORS['primary']} 100%);
                border-radius: 50%;
                box-shadow: 0 0 25px rgba(198, 93, 59, 0.35);
                display: flex;
                align-items: center;
                justify-content: center;
                color: #FFFFFF;
                font-weight: 700;
                font-size: 14px;
                animation: breatheAnimation 14s infinite ease-in-out;
            }}
            @keyframes breatheAnimation {{
                0% {{
                    transform: scale(1.0);
                    opacity: 0.85;
                }}
                28% {{
                    transform: scale(2.2);
                    opacity: 1.0;
                    box-shadow: 0 0 40px rgba(198, 93, 59, 0.55);
                }}
                57% {{
                    transform: scale(2.2);
                    opacity: 1.0;
                }}
                100% {{
                    transform: scale(1.0);
                    opacity: 0.85;
                }}
            }}
            .cue-text {{
                font-size: 20px;
                font-weight: 700;
                color: {COLORS['text_dark']};
                min-height: 32px;
                margin-top: 10px;
            }}
            .sub-cue {{
                font-size: 13px;
                color: {COLORS['text_muted']};
                margin-top: 4px;
            }}
        </style>
        </head>
        <body>
            <div class="pacer-container">
                <div style="font-size: 12px; font-weight: 700; text-transform: uppercase; letter-spacing: 1.5px; color: {COLORS['primary']};">4-4-6 Calming Cadence</div>
                <div class="circle-wrapper">
                    <div class="breathe-circle"></div>
                </div>
                <div id="cue" class="cue-text">Breathe In Gently...</div>
                <div id="sub" class="sub-cue">Expand chest through nose (4s)</div>
            </div>
            <script>
                const cues = [
                    {{ text: "Breathe In Gently...", sub: "Expand your chest smoothly (4s)", time: 0 }},
                    {{ text: "Hold Softly...", sub: "Rest in stillness (4s)", time: 4000 }},
                    {{ text: "Exhale Slowly...", sub: "Release tension through mouth (6s)", time: 8000 }}
                ];
                function updateCues() {{
                    const now = Date.now() % 14000;
                    if (now < 4000) {{
                        document.getElementById('cue').innerText = "Inhale...";
                        document.getElementById('sub').innerText = "Fill lungs gently through nose (4s)";
                    }} else if (now < 8000) {{
                        document.getElementById('cue').innerText = "Hold Gently...";
                        document.getElementById('sub').innerText = "Stay steady and calm (4s)";
                    }} else {{
                        document.getElementById('cue').innerText = "Exhale Completely...";
                        document.getElementById('sub').innerText = "Long, steady release through mouth (6s)";
                    }}
                }}
                setInterval(updateCues, 250);
            </script>
        </body>
        </html>
        """
        components.html(pacer_html, height=360)

    # =========================================================================
    # TAB 4: Interactive Cognitive Reframing Studio
    # =========================================================================
    with tab_reframe:
        st.markdown(
            f"""
            <div style="background:{COLORS['surface']};border:1.5px solid {COLORS['border_subtle']};border-radius:14px;padding:22px 26px;margin-bottom:20px;box-shadow:0 4px 16px {COLORS['card_shadow']};">
                <h3 style="font-size:20px;color:{COLORS['text_dark']};margin:0 0 6px 0;">🧠 Cognitive Defusion Studio</h3>
                <p style="font-size:14px;color:{COLORS['text_muted']};margin:0;line-height:1.5;">
                    Enter an automatic negative or anxious thought. ANTARA breaks down the cognitive distortion and produces 3 kinder, grounded, and realistic alternative perspectives.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

        with st.form("reframe_studio_form"):
            user_thought = st.text_input(
                "Your automatic thought right now:",
                placeholder="e.g. 'If I mess up this presentation tomorrow, everyone will think I am incompetent'...",
                key="studio_thought_input"
            )
            submit_reframe = st.form_submit_button("🔍 Analyze & Reframe Thought", type="primary", use_container_width=True)

        if submit_reframe and user_thought.strip():
            thought_text = user_thought.strip()
            lower_th = thought_text.lower()

            # Distortion Identification
            distortion = "Catastrophizing & Black-and-White Thinking"
            if any(w in lower_th for w in ["always", "never", "everyone", "nobody"]):
                distortion = "Overgeneralization & Absolute Thinking"
            elif any(w in lower_th for w in ["should", "must", "ought"]):
                distortion = "Rigid 'Should' Demands"
            elif any(w in lower_th for w in ["failure", "incompetent", "stupid", "idiot"]):
                distortion = "Affective Self-Labeling"

            # 3 Distinct Reframed Perspectives
            alt1 = f"<b>The Compassionate Friend View:</b> If a close friend shared: <i>\"{thought_text}\"</i>, you would never confirm that harsh verdict. You would remind them that a single performance does not define their worth or capability."
            alt2 = f"<b>The Empirical Reality Check:</b> One outcome or difficult moment is not the entire story. Even if things don't go perfectly, mistakes are normal learning opportunities that professionals handle every day."
            alt3 = f"<b>The Action-Oriented Anchor:</b> Shift focus from what people might think to what is in your hands right now: prepare just 2 key slides or bullet points calmly, and let the rest take care of itself."

            reframe_card = (
                f'<div style="background:{COLORS["surface"]};border:1.5px solid {COLORS["border_subtle"]};border-left:8px solid {COLORS["accent_sage"]};border-radius:16px;padding:24px 28px;box-shadow:0 4px 16px {COLORS["card_shadow"]};margin-top:16px;">'
                f'<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;flex-wrap:wrap;gap:8px;">'
                f'<span style="font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:1px;color:{COLORS["primary"]};">COGNITIVE DEFUSION ANALYSIS</span>'
                f'<span style="background:{COLORS["accent_peach"]};color:{COLORS["primary"]};font-size:12px;font-weight:700;padding:4px 12px;border-radius:12px;">Distortion: {distortion}</span>'
                f'</div>'
                f'<div style="font-size:15px;color:{COLORS["text_dark"]};margin-bottom:14px;"><b>Original Thought:</b> <i>“{thought_text}”</i></div>'
                f'<div style="background:{COLORS["bg_warm"]};border-radius:10px;padding:14px 18px;margin-bottom:10px;font-size:14px;color:{COLORS["text_dark"]};line-height:1.5;">{alt1}</div>'
                f'<div style="background:{COLORS["bg_warm"]};border-radius:10px;padding:14px 18px;margin-bottom:10px;font-size:14px;color:{COLORS["text_dark"]};line-height:1.5;">{alt2}</div>'
                f'<div style="background:{COLORS["bg_warm"]};border-radius:10px;padding:14px 18px;font-size:14px;color:{COLORS["text_dark"]};line-height:1.5;">{alt3}</div>'
                f'</div>'
            )
            st.markdown(reframe_card, unsafe_allow_html=True)

    st.markdown("<div style='height: 24px;'></div>", unsafe_allow_html=True)

    # Bottom Crisis & External Help Banner
    st.markdown(
        f"""
        <div style="
            background: {COLORS['accent_peach']};
            border: 1.5px solid {COLORS['border_subtle']};
            border-radius: 14px;
            padding: 20px 24px;
            margin-top: 10px;
        ">
            <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 8px;">
                <span style="font-size: 22px;">🤝</span>
                <b style="font-size: 16px; color: {COLORS['text_dark']};">Need Someone to Listen Right Now?</b>
            </div>
            <p style="font-size: 14px; color: {COLORS['text_dark']}; margin: 0 0 12px 0; line-height: 1.5;">
                These practices are supportive micro-actions for daily emotional wellness. If you are experiencing overwhelming distress or feeling unsafe, free confidential listeners are ready to help you 24/7.
            </p>
            <div style="display: flex; gap: 14px; flex-wrap: wrap;">
                <span style="background: {COLORS['surface']}; padding: 6px 14px; border-radius: 10px; font-size: 13px; font-weight: 700; color: {COLORS['primary']};">
                    📞 Tele-MANAS: 14416 / 1800 891 4416
                </span>
                <span style="background: {COLORS['surface']}; padding: 6px 14px; border-radius: 10px; font-size: 13px; font-weight: 700; color: {COLORS['primary']};">
                    📞 Vandrevala Foundation: +91 9999 666 555
                </span>
                <span style="background: {COLORS['surface']}; padding: 6px 14px; border-radius: 10px; font-size: 13px; font-weight: 700; color: {COLORS['primary']};">
                    📞 National Crisis Hotline: 988
                </span>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

# Standalone execution for native Streamlit navigation
if __name__ == "__main__":
    from utils.page_setup import setup_page_environment
    setup_page_environment("Support Pathways")
    render_support_pathways_page()


