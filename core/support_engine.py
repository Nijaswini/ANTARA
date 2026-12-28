"""
ANTARA - Emotional Support & Actionable Reflection Engine
Generates context-aware, practical, step-by-step actionable emotional support.
Avoids generic platitudes like 'stay positive' or 'everything will be fine'.
Provides concrete micro-actions, cognitive perspective anchoring, and thoughtful follow-up questions.
"""
from typing import Dict, Any, List, Optional

def generate_supportive_response(
    dominant_emotion: str,
    context_theme: str,
    safety_level: str,
    intensity: float,
    user_text: str = ""
) -> Dict[str, Any]:
    """
    Produce a compassionate, context-specific, highly actionable supportive reflection.
    Returns both structured components and a unified markdown presentation.
    """
    lower_input = user_text.lower() if user_text else ""

    # Priority 1: Crisis & High-Priority Safety Signal
    if "High-priority" in safety_level or dominant_emotion == "Acute Crisis Distress":
        return {
            "validation": "I can hear how much unbearable pain and exhaustion you are carrying right now. Your life has profound worth, even when the darkness feels completely overwhelming.",
            "action_steps": [
                "Please pause right now. You do not have to carry this immense weight by yourself.",
                "If you are in immediate danger of hurting yourself, please call emergency services (112 / 911 / 988) or go to the nearest emergency room immediately.",
                "Connect right now with compassionate, free, confidential listeners who are ready to support you 24/7:\n  • **Tele-MANAS:** Call **14416** or **1800-891-4416** (Toll-Free across India)\n  • **Vandrevala Foundation:** Call **+91 9999 666 555** (24/7 Crisis Counseling)\n  • **KIRAN Helpline:** Call **1800-599-0019**\n  • **International Crisis Line:** Call or text **988**",
                "Reach out to someone you trust—a friend, family member, teacher, or counselor—and say: *'I am going through a crisis and I need someone with me right now.'*"
            ],
            "anchor": "Please protect your safety right now. Reaching out for help is a sign of profound strength.",
            "follow_up_question": "Can you reach out to one of the free crisis hotlines above or contact a trusted person right now?",
            "is_crisis": True
        }

    # Priority 2: Concerning Signals (Prolonged Distress / Hopelessness)
    if "Concerning" in safety_level:
        return {
            "validation": "It sounds like you have been carrying deep emotional strain for a long time, and you feel worn down by it. Your feelings are completely valid, and you deserve gentle support.",
            "action_steps": [
                "Take a moment to simply stop pushing yourself. Give yourself permission to pause for the rest of today.",
                "Drink a glass of water, step outside for a few minutes of natural light, and take five slow, grounding breaths.",
                "Confide in one trusted person—send a simple message: *'I've been having a really hard time lately, could we talk for a few minutes?'*",
                "Consider speaking with a licensed mental health counselor or calling a free support line like Vandrevala Foundation (+91 9999 666 555) for confidential guidance."
            ],
            "anchor": "You don't have to navigate this heavy season alone. Taking one gentle step today is more than enough.",
            "follow_up_question": "Who is one person in your life you feel safest talking to when things feel heavy?",
            "is_crisis": False
        }

    # Priority 3: Context-Specific Actionable Reflections

    # Scenario A: Academic Pressure & Exam Anxiety
    if "Academic" in context_theme or "exam" in lower_input or "study" in lower_input:
        return {
            "validation": "It sounds like you're feeling overwhelmed by your exam, especially because you're unsure where to begin. You don't have to master everything at once.",
            "action_steps": [
                "Take a few slow, deep breaths right now to let your nervous system settle.",
                "Identify the specific subject or topic that is causing you the most confusion.",
                "Choose just one small, manageable concept and focus on it for 20 minutes without looking at anything else.",
                "Solve or review two or three questions related strictly to that single concept.",
                "If you are still stuck, write down your exact question so you can ask a professor, classmate, or friend tomorrow."
            ],
            "anchor": "Instead of worrying about the entire exam syllabus, focus entirely on the next small step you can take right now.",
            "follow_up_question": "Which specific subject or chapter is creating the most stress for you today?",
            "is_crisis": False
        }

    # Scenario B: Workplace Stress & Workload Overload
    if "Workplace" in context_theme or "too much work" in lower_input or "overworked" in lower_input or "workload" in lower_input:
        return {
            "validation": "Carrying an overwhelming pile of work and facing mounting deadlines is physically and mentally exhausting. Feeling overloaded is a natural reaction when demands exceed your available capacity.",
            "action_steps": [
                "Step away from your workstation for 5 minutes. Stretch, drink water, and let your eyes rest from screens.",
                "Do a quick 'brain dump': write down all pending tasks onto a single sheet of paper to get them out of your head.",
                "Select the top 1 or 2 items that genuinely must be done today. Deliberately move the rest to tomorrow.",
                "Communicate proactively with your manager or team: set clear, realistic expectations regarding delivery bandwidth.",
                "Set a firm stopping time for work tonight so your mind has space to reset."
            ],
            "anchor": "You do not need to finish everything at once—you only need to complete the single next priority.",
            "follow_up_question": "Which single task on your plate is creating the heaviest pressure right now?",
            "is_crisis": False
        }

    # Scenario C: Relationship Betrayal & Interpersonal Conflict
    if "Relationship" in context_theme or "betrayed" in lower_input or "trust" in lower_input or "friend" in lower_input and dominant_emotion == "anger":
        return {
            "validation": "Finding out that someone you trusted has broken that trust is deeply hurtful and infuriating. Your anger and disappointment are completely understandable responses to feeling betrayed.",
            "action_steps": [
                "Pause before sending any immediate messages or reacting while emotional adrenaline is high.",
                "Write out your raw, unfiltered thoughts in a private note to process your feelings without consequences.",
                "Give yourself permission to take physical and digital space from this person until your head feels clear.",
                "Identify what specific boundary was crossed and what you need going forward to protect your peace.",
                "Talk things through with a neutral, grounded friend who can listen without fueling unnecessary drama."
            ],
            "anchor": "Protecting your emotional boundaries and taking space is not an overreaction—it is necessary self-care.",
            "follow_up_question": "Would it feel more restorative to take some distance right now, or do you feel a need to express your boundaries directly?",
            "is_crisis": False
        }

    # Scenario D: Loneliness & Social Disconnection
    if "Loneliness" in context_theme or "lonely" in lower_input or "nobody understands" in lower_input or dominant_emotion == "sadness":
        return {
            "validation": "Feeling disconnected and believing that nobody understands you is an intensely heavy and isolating feeling. What you are experiencing is real, and your need for understanding is completely valid.",
            "action_steps": [
                "Treat yourself with extra tenderness today. Wrap yourself in a warm blanket, rest, or prepare a comforting warm drink.",
                "Allow yourself to feel sad without scolding yourself for feeling this way.",
                "Reach out with a low-pressure message to one person you haven't spoken with in a while (even a simple meme or quick hello).",
                "Engage your senses: step outside for fresh air, listen to a favorite playlist, or write down your thoughts in a journal.",
                "Remind yourself that periods of isolation, while painful, are temporary seasons rather than a permanent verdict on your life."
            ],
            "anchor": "Loneliness often convinces us we are permanently invisible, but this feeling is a temporary wave, not who you are.",
            "follow_up_question": "Is there a comforting activity or a familiar space that usually brings you a bit of peace on quiet days?",
            "is_crisis": False
        }

    # Scenario E: Emotional Frustration & Roadblocks
    if "Frustration" in context_theme or dominant_emotion == "frustration":
        return {
            "validation": "Hitting repeated roadblocks and putting in hours of effort without seeing progress is deeply exasperating. It makes complete sense that you feel annoyed and worn down.",
            "action_steps": [
                "Step completely away from the problem for 15 minutes. Continued effort while agitated usually creates more errors.",
                "Change your physical state: wash your face with cool water, stretch, or take a quick walk.",
                "Break down the roadblock into its smallest observable symptom. What is the single component failing?",
                "Explain the problem aloud to an imaginary listener or write it out in plain, simple terms.",
                "If you are still hitting a wall, pause for today and revisit it tomorrow with a fresh set of eyes."
            ],
            "anchor": "Stepping back is not giving up—it allows your cognitive bandwidth to recover so you can solve the problem with clarity.",
            "follow_up_question": "What is the specific bottleneck or error that has been blocking you today?",
            "is_crisis": False
        }

    # Scenario F: General Anxiety or Worry
    if dominant_emotion in ["nervousness", "fear"]:
        return {
            "validation": "Anticipatory anxiety and fear can make everything feel urgent and threatening all at once. Your body is trying to protect you, but you are safe in this present moment.",
            "action_steps": [
                "Practice 4-4-4-4 box breathing: Inhale for 4 counts, hold for 4, exhale for 4, hold for 4. Repeat 4 times.",
                "Use the 5-4-3-2-1 technique: Name 5 things you can see, 4 you can touch, 3 you can hear, 2 you can smell, and 1 you can taste.",
                "Ask yourself: *'Is this threat happening right this second, or am I anticipating what might happen later?'*",
                "Write down the worst-case scenario your mind is generating, then write the most likely, balanced outcome.",
                "Choose one small task right in front of you that is 100% within your immediate control."
            ],
            "anchor": "You don't have to control the future right now. Focus only on this present breath.",
            "follow_up_question": "What is the primary thought that is making your mind feel most uneasy right now?",
            "is_crisis": False
        }

    # Scenario G: Positive Emotions (Joy, Gratitude, Love)
    if dominant_emotion in ["joy", "gratitude", "love"]:
        return {
            "validation": "It is wonderful to pause and honor this moment of genuine joy, warmth, or appreciation. Savoring uplifting experiences deeply reinforces emotional vitality.",
            "action_steps": [
                "Pause for 60 seconds and allow yourself to truly feel this lightness in your body without rushing ahead.",
                "Share this positive news or feeling with someone who champions and supports you.",
                "Write down what made this experience so meaningful so you can look back on it on tougher days.",
                "Take a moment to acknowledge the effort, patience, or kindness that brought this moment to life."
            ],
            "anchor": "Savoring joy is an active practice that builds enduring resilience.",
            "follow_up_question": "What part of this experience brought you the greatest sense of fulfillment today?",
            "is_crisis": False
        }

    # Fallback / Balanced Baseline
    return {
        "validation": "Your reflection carries meaningful emotional depth. Taking the time to put your thoughts into words is a healthy, grounded first step.",
        "action_steps": [
            "Take three conscious, rhythmic breaths to center your thoughts.",
            "Identify the main theme or feeling that stands out most clearly to you right now.",
            "Give yourself permission to address your day one task at a time rather than all at once."
        ],
        "anchor": "Small, mindful actions consistently build the clearest path forward.",
        "follow_up_question": "How can you be kind to yourself as you navigate the rest of your day?",
        "is_crisis": False
    }

def format_supportive_reflection_markdown(resp: Dict[str, Any]) -> str:
    """
    Format structured reflection components into clean, empathetic, readable markdown.
    """
    validation = resp.get("validation", "")
    actions = resp.get("action_steps", [])
    anchor = resp.get("anchor", "")
    question = resp.get("follow_up_question", "")

    actions_md = "\n".join([f"{i+1}. {step}" for i, step in enumerate(actions)])

    md_output = f"{validation}\n\n**Try this right now:**\n\n{actions_md}\n\n{anchor}"
    if question:
        md_output += f"\n\n💬 *{question}*"

    return md_output
