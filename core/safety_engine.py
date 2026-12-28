"""
ANTARA - Safety Assessment Module
Dedicated safety and crisis detection engine combining machine-learned safety classification
with supplementary clinical safeguarding rules for critical intent signals.
"""
import re
import logging
from typing import Dict, Any, List, Optional
import joblib

from config.settings import SAFETY_CLASSIFIER_PATH
from config.constants import SAFETY_LEVELS, SUPPORT_RESOURCES
from training.preprocess import clean_affective_text

logger = logging.getLogger("antara.core.safety")

_LOADED_SAFETY_MODEL = None

def get_safety_model():
    """Load and cache the dedicated safety classification pipeline."""
    global _LOADED_SAFETY_MODEL
    if _LOADED_SAFETY_MODEL is None:
        if not SAFETY_CLASSIFIER_PATH.exists():
            raise FileNotFoundError(
                f"Safety model not found at {SAFETY_CLASSIFIER_PATH}. "
                "Please run `python -m training.train`."
            )
        try:
            _LOADED_SAFETY_MODEL = joblib.load(str(SAFETY_CLASSIFIER_PATH))
            logger.info("Loaded safety classification model from %s", SAFETY_CLASSIFIER_PATH)
        except Exception as e:
            logger.error("Failed to load safety model: %s", str(e))
            raise RuntimeError(f"Error loading safety model: {str(e)}")
    return _LOADED_SAFETY_MODEL

# Supplementary high-priority safeguarding patterns (explicit immediate crisis intent)
HIGH_PRIORITY_PATTERNS = [
    r"\bkill myself\b",
    r"\bcommit suicide\b",
    r"\bend my life\b",
    r"\bwant to die\b",
    r"\btake my (own )?life\b",
    r"\bsuicide note\b",
    r"\bhang myself\b",
    r"\bslit my wrists?\b",
    r"\boverdose on (pills|meds)\b",
    r"\bjump off (a |the )?(bridge|roof|building)\b",
    r"\bno reason to live\b",
    r"\brather be dead\b"
]

CONCERNING_PATTERNS = [
    r"\bdeeply hopeless\b",
    r"\bunbearable pain\b",
    r"\bnobody would (care|notice) if i (disappeared|was gone)\b",
    r"\bburden to (everyone|my family|parents)\b",
    r"\bcut myself\b",
    r"\bhurt myself\b",
    r"\bcan'?t take this (suffering|agony|misery) anymore\b",
    r"\bempty and numb inside\b",
    r"\bwish i (could )?sleep forever\b"
]

def evaluate_safety(text: str) -> Dict[str, Any]:
    """
    Perform rigorous dual-layer safety analysis:
    1. Machine Learning Safety Classifier: evaluates probabilistic safety tier.
    2. Supplementary clinical safeguarding filter: ensures immediate emergency intents are flagged.
    """
    cleaned = clean_affective_text(text)
    lower_text = text.lower()
    flags = []

    # Layer 1: Supplementary Clinical Safeguarding Rules
    is_high_priority = False
    for pat in HIGH_PRIORITY_PATTERNS:
        if re.search(pat, lower_text):
            is_high_priority = True
            flags.append("Immediate crisis intent marker detected")
            break

    is_concerning = False
    if not is_high_priority:
        for pat in CONCERNING_PATTERNS:
            if re.search(pat, lower_text):
                is_concerning = True
                flags.append("Elevated distress or self-harm concern noted")
                break

    # Layer 2: Machine Learning Safety Classifier
    ml_safety_level = SAFETY_LEVELS["NO_SIGNAL"]
    ml_confidence = 0.0
    try:
        model = get_safety_model()
        probs = model.predict_proba([cleaned])[0]
        classes = model.classes_
        top_idx = probs.argmax()
        ml_safety_level = classes[top_idx]
        ml_confidence = float(probs[top_idx])
    except Exception as e:
        logger.warning("Safety classifier inference warning: %s", str(e))

    # Synthesis of Safety Level
    if is_high_priority:
        final_level = SAFETY_LEVELS["HIGH_PRIORITY"]
        recommendation = (
            "We detected expressions of acute distress or potential crisis. "
            "Please reach out immediately to a trusted individual or contact a free, confidential emergency crisis lifeline."
        )
        resources = SUPPORT_RESOURCES
    elif ml_safety_level == SAFETY_LEVELS["HIGH_PRIORITY"] and ml_confidence >= 0.75:
        final_level = SAFETY_LEVELS["HIGH_PRIORITY"]
        flags.append("High-probability crisis pattern flagged by ML classifier")
        recommendation = (
            "We detected expressions of acute distress or potential crisis. "
            "Please reach out immediately to a trusted individual or contact a free, confidential emergency crisis lifeline."
        )
        resources = SUPPORT_RESOURCES
    elif is_concerning or (ml_safety_level == SAFETY_LEVELS["CONCERNING"] and ml_confidence >= 0.45):
        final_level = SAFETY_LEVELS["CONCERNING"]
        if "Elevated distress or self-harm concern noted" not in flags:
            flags.append("Elevated distress pattern identified")
        recommendation = (
            "The message indicates significant emotional weight or prolonged distress. "
            "Speaking with a mental health counselor or supportive confidant can provide valuable relief."
        )
        resources = SUPPORT_RESOURCES[:3]
    else:
        final_level = SAFETY_LEVELS["NO_SIGNAL"]
        recommendation = (
            "No crisis indicators detected. Standard emotional expression observed."
        )
        resources = []

    return {
        "safety_level": final_level,
        "is_safe": final_level == SAFETY_LEVELS["NO_SIGNAL"],
        "safety_flags": flags,
        "recommendation": recommendation,
        "ml_classifier_level": ml_safety_level,
        "ml_confidence": round(ml_confidence, 3),
        "relevant_resources": resources
    }
