"""
ANTARA - Contextual Analysis Engine
Identifies textual themes grounded strictly in observed linguistic patterns and multi-word phrases.
Distinguishes academic pressure, workplace overload, relationship trust, loneliness, and life stress.
"""
import re
from typing import Dict, Any, List

# Multi-word and single-token domain indicator patterns with importance weights
CONTEXT_THEME_PATTERNS = {
    "Academic Pressure & Exam Anxiety": [
        (r"\b(exam|exams|test|tests|midterm|final|finals|viva)\b", 2.5),
        (r"\b(worried about (my |the )?exam|study|studying|syllabus|coursework)\b", 3.0),
        (r"\b(don'?t understand what to do|can'?t understand|don'?t know what to study)\b", 2.5),
        (r"\b(semester|cgpa|gpa|grades?|marks|failing|failed|pass|homework|assignment)\b", 2.0),
        (r"\b(college|university|professor|teacher|faculty|submission deadline)\b", 1.8),
        (r"\b(academic|dissertation|thesis|lab report|aptitude test)\b", 2.0)
    ],
    "Workplace Stress & Workload Overload": [
        (r"\b(too much work|workload|overworked|buried under work)\b", 3.0),
        (r"\b(work to complete|office|boss|manager|client|deliverables)\b", 2.5),
        (r"\b(deadline|deadlines|shift|overtime|burnout|burned out)\b", 2.5),
        (r"\b(job|career|workplace|employment|promotion|hiring|resignation)\b", 1.8),
        (r"\b(meeting|meetings|project partner|client feedback|corporate)\b", 1.8)
    ],
    "Relationship Concerns & Interpersonal Trust": [
        (r"\b(betrayed my trust|broke my trust|betrayal|betrayed|backstabbed)\b", 3.5),
        (r"\b(friend betrayed|friendship|best friend|close friend)\b", 3.0),
        (r"\b(partner|boyfriend|girlfriend|dating|breakup|broke up|ex)\b", 2.5),
        (r"\b(cheated|cheating|lie to my face|lied to me|two-faced)\b", 2.5),
        (r"\b(argument|fight with friend|misunderstanding|ghosted|distance)\b", 2.0),
        (r"\b(relationship|relationships|trust issues|trusting)\b", 2.0)
    ],
    "Loneliness & Social Isolation": [
        (r"\b(nobody (seems to )?understand(s)?( me)?|no one understands)\b", 3.5),
        (r"\b(feel(ing)? (so )?lonely|loneliness|all alone|completely alone)\b", 3.0),
        (r"\b(nobody cares|no one cares|nobody to talk to|invisible to everyone)\b", 3.0),
        (r"\b(isolated|isolation|left out|disconnected|alienated)\b", 2.5),
        (r"\b(no friends|lost all my friends|sitting alone)\b", 2.0)
    ],
    "Family-Related Concerns": [
        (r"\b(parents?|mother|father|mom|dad|mom and dad)\b", 2.0),
        (r"\b(family expectations|family pressure|strict parents|disappointed my parents)\b", 3.0),
        (r"\b(sister|brother|sibling|household|home life|relatives)\b", 1.8)
    ],
    "Personal Uncertainty & Existential Dilemmas": [
        (r"\b(lost and confused|don'?t know who i am|direction in life)\b", 2.5),
        (r"\b(future|uncertain|uncertainty|purpose|choice|decision|dilemma)\b", 2.0),
        (r"\b(what should i do|what to do with my life|stuck in life)\b", 2.5)
    ],
    "Emotional Frustration & Technical Roadblocks": [
        (r"\b(code (refuses|won'?t) to compile|debugging|syntax error|segmentation fault)\b", 3.0),
        (r"\b(stuck|bug|error|crashes|crashing|pulling my hair out in frustration)\b", 2.5),
        (r"\b(driving me crazy|banging my head|bureaucracy|pointless obstacle)\b", 2.5)
    ],
    "Fear & Acute Anxiety": [
        (r"\b(panic attack|panicking|terrified|shaking with fear|butterflies in stomach)\b", 3.0),
        (r"\b(afraid|dread|dreading|frightened|paralyzed with dread)\b", 2.5),
        (r"\b(heart racing|palms sweaty|sweating profusely)\b", 2.0)
    ],
    "Positive Experiences & Accomplishment": [
        (r"\b(won the (hackathon|match|game|award)|received the offer|scholarship)\b", 3.0),
        (r"\b(celebrating|ecstatic|thrilled|cannot stop smiling|best day)\b", 2.5),
        (r"\b(grateful|blessed|cherish|succeeded|proud of myself|pure happiness)\b", 2.0)
    ]
}

def analyze_context(text: str) -> Dict[str, Any]:
    """
    Ground contextual theme identification in verified multi-word phrase and keyword matches.
    Provides empathetic, cautious natural-language interpretation without speculative diagnoses.
    """
    if not text:
        return {
            "theme": "Context could not be confidently identified.",
            "confidence": 0.0,
            "indicators": [],
            "cautious_interpretation": "Context could not be confidently identified."
        }

    lower_text = text.lower()
    theme_scores: Dict[str, float] = {}
    theme_matches: Dict[str, List[str]] = {}

    for theme, patterns in CONTEXT_THEME_PATTERNS.items():
        total_score = 0.0
        matched_indicators = []
        for pat_str, weight in patterns:
            found = re.findall(pat_str, lower_text)
            if found:
                for match in found:
                    match_token = match[0] if isinstance(match, tuple) else match
                    if match_token and match_token not in matched_indicators:
                        matched_indicators.append(match_token)
                total_score += weight * len(found)

        if total_score > 0:
            theme_scores[theme] = total_score
            theme_matches[theme] = matched_indicators

    if not theme_scores:
        return {
            "theme": "General emotional expression",
            "confidence": 0.40,
            "indicators": [],
            "cautious_interpretation": (
                "The message expresses personal emotional feelings without prominent domain-specific triggers "
                "(such as exams, workplace workload, or relationship disputes)."
            )
        }

    # Sort themes descending by weighted score
    sorted_themes = sorted(theme_scores.items(), key=lambda x: x[1], reverse=True)
    dominant_theme, top_score = sorted_themes[0]
    matched_words = theme_matches[dominant_theme]

    # Normalized confidence score
    confidence = min(0.96, round(0.45 + (top_score * 0.12), 2))

    # Cautious grounded interpretation
    indicators_preview = ", ".join([f"“{w}”" for w in matched_words[:4]])
    interpretation = (
        f"The message strongly indicates contextual themes of **{dominant_theme}**, "
        f"evidenced by situational cues such as {indicators_preview}. "
        "This contextual environment directly informs the user's emotional responses."
    )

    return {
        "theme": dominant_theme,
        "confidence": confidence,
        "indicators": matched_words,
        "cautious_interpretation": interpretation
    }
