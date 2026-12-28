"""
ANTARA - Helper Utilities
Formatting, color mapping, metrics calculation, and presentation utilities.
"""
from typing import Dict, Any, List
from config.constants import EMOTION_COLORS, COLORS

def get_emotion_color(emotion: str) -> str:
    """Return mapped palette hex color for given emotion label."""
    return EMOTION_COLORS.get(emotion.lower(), COLORS["primary"])

def format_percentage(val: float) -> str:
    """Format floating point score as percentage string."""
    return f"{val * 100:.1f}%"

def truncate_text(text: str, max_chars: int = 75) -> str:
    """Safely truncate text for preview cards."""
    if not text:
        return ""
    if len(text) <= max_chars:
        return text
    return text[:max_chars - 3] + "..."

def calculate_emotional_entropy(scores: Dict[str, float]) -> float:
    """
    Calculate Shannon entropy of the emotion probability distribution.
    Higher entropy indicates emotional ambivalence/complexity.
    Lower entropy indicates distinct, unequivocal emotional state.
    """
    import math
    entropy = 0.0
    for p in scores.values():
        if p > 1e-7:
            entropy -= p * math.log2(p)
    return round(entropy, 3)

def get_safety_badge_meta(safety_level: str) -> Dict[str, str]:
    """Return styling metadata for safety levels using centralized color system."""
    if "High-priority" in safety_level:
        return {
            "badge_color": COLORS["emotional_highlight"], # Electric Coral (#FF6B6B)
            "bg_color": COLORS["pale_coral"],             # Pale Coral (#FFF0EE)
            "icon": "🚨",
            "status": "High-Priority Support Active"
        }
    elif "Concerning" in safety_level:
        return {
            "badge_color": COLORS["accent_amber"],        # Sunshine Amber (#FFC857)
            "bg_color": COLORS["pale_amber"],             # Pale Amber (#FFF6DF)
            "icon": "⚠️",
            "status": "Concerning Signal Noted"
        }
    else:
        return {
            "badge_color": COLORS["accent_sage"],         # Sage Green (#7A9A7E)
            "bg_color": COLORS["pale_teal"],              # Pale Sage (#F0F5F1)
            "icon": "🛡️",
            "status": "Standard Baseline"
        }

