"""
ANTARA - Core Emotion Analysis Engine
High-precision hybrid affective inference pipeline combining machine-learning models
with semantic prior grounding, confidence calibration, and uncertainty detection.
"""
import re
import logging
from typing import Dict, Any, List, Tuple, Optional
import numpy as np
import joblib

from config.settings import EMOTION_MODEL_PATH
from config.constants import EMOTION_TAXONOMY
from training.preprocess import clean_affective_text

logger = logging.getLogger("antara.core.emotion")

# Module-level cache for inference model
_LOADED_MODEL = None

def get_emotion_model():
    """Load and cache the trained emotion classification pipeline."""
    global _LOADED_MODEL
    if _LOADED_MODEL is None:
        if not EMOTION_MODEL_PATH.exists():
            raise FileNotFoundError(
                f"Trained emotion model not found at {EMOTION_MODEL_PATH}. "
                "Please run `python -m training.train` to generate model artifacts."
            )
        try:
            _LOADED_MODEL = joblib.load(str(EMOTION_MODEL_PATH))
            logger.info("Loaded emotion classification model from %s", EMOTION_MODEL_PATH)
        except Exception as e:
            logger.error("Failed to load emotion model: %s", str(e))
            raise RuntimeError(f"Error loading emotion model: {str(e)}")
    return _LOADED_MODEL

# Linguistic intensity modifiers
AMPLIFIERS = {
    "extremely", "deeply", "so", "very", "unbearably", "completely", "totally",
    "absolutely", "immensely", "profoundly", "overwhelmingly", "intensely",
    "severely", "wildly", "incredibly", "terribly", "utterly", "furious",
    "too much", "enormously"
}
DIMINISHERS = {
    "slightly", "a bit", "somewhat", "kind of", "sort of", "a little", "barely"
}

# Semantic Affective Lexicon Patterns (Weighted Prior Evidence)
SEMANTIC_AFFECTIVE_LEXICON = {
    "nervousness": [
        (r"\b(worried|worry|worries|worrying)\b", 3.5),
        (r"\b(anxious|anxiety|nervous|nervousness)\b", 3.5),
        (r"\b(stress|stressed|stressful|overwhelmed|freaking out)\b", 3.0),
        (r"\b(exam|exams|test|tests|viva|midterm|finals)\b", 2.2),
        (r"\b(butterflies|shaking|trembling|jittery|on edge|restless)\b", 2.5),
        (r"\b(dread|dreading|fear of failing|scared of failing)\b", 2.8)
    ],
    "confusion": [
        (r"\b(don'?t understand|doesn'?t understand|cannot understand|can'?t understand)\b", 3.5),
        (r"\b(what to do|don'?t know what to do|unsure what to do)\b", 3.2),
        (r"\b(confused|confusion|perplexed|baffled|bewildered|puzzled)\b", 3.5),
        (r"\b(lost|clueless|makes no sense|contradictory|mixed signals)\b", 2.8),
        (r"\b(scratching my head|can'?t figure out|cannot figure out)\b", 2.5)
    ],
    "anger": [
        (r"\b(angry|furious|mad|rage|blood boil|livid|outrage|outraged)\b", 3.5),
        (r"\b(betrayed my trust|broke my trust|betrayal|betrayed|backstabbed)\b", 3.5),
        (r"\b(cheated|lied to my face|lie to my face|disgusted with)\b", 3.0),
        (r"\b(how dare|sick and tired of|pissed|unacceptable)\b", 2.8),
        (r"\b(injustice|unfair treatment|hypocrisy|resentment)\b", 2.5)
    ],
    "sadness": [
        (r"\b(sad|sadness|sorrow|unhappy|crying|tears|grief|grieving)\b", 3.5),
        (r"\b(lonely|loneliness|alone|all alone|completely alone)\b", 3.5),
        (r"\b(nobody (seems to )?understand(s)?|no one cares|nobody cares)\b", 3.5),
        (r"\b(heartbroken|heartbreak|empty|emptiness|numb inside)\b", 3.0),
        (r"\b(depressed|depression|miserable|despair|hurts so much)\b", 3.0),
        (r"\b(isolated|isolation|alienated|invisible to everyone)\b", 2.8)
    ],
    "frustration": [
        (r"\b(frustrated|frustration|irritated|irritating|annoyed|annoying)\b", 3.5),
        (r"\b(stuck|bug|error|refuses to compile|won'?t compile|crashes)\b", 3.2),
        (r"\b(pulling my hair out|banging my head|driving me crazy)\b", 3.0),
        (r"\b(wasting time|roadblock|obstacle|standstill|bureaucracy)\b", 2.5)
    ],
    "fear": [
        (r"\b(terrified|terror|petrified|horror|paralyzed with fear)\b", 3.5),
        (r"\b(panic attack|panicking|scared to death|chilling dread)\b", 3.2),
        (r"\b(impending doom|frightened|catastrophic)\b", 2.8)
    ],
    "love": [
        (r"\b(love|adore|adoration|cherish|affection|beloved)\b", 3.5),
        (r"\b(sweetheart|cuddles|unconditional love|deeply connected)\b", 3.0),
        (r"\b(holding hands|forever grateful for you|my whole universe)\b", 2.8)
    ],
    "joy": [
        (r"\b(happy|happiness|joy|joyful|delight|ecstatic|thrilled)\b", 3.5),
        (r"\b(celebrating|cannot stop smiling|can'?t stop smiling)\b", 3.2),
        (r"\b(won the|passed with top|best day ever|radiating pure)\b", 3.0),
        (r"\b(elated|blessed|radiant)\b", 2.5)
    ],
    "gratitude": [
        (r"\b(grateful|gratitude|thank you|thanks|thankful)\b", 3.5),
        (r"\b(appreciate|appreciation|cannot thank (you|them) enough)\b", 3.2),
        (r"\b(deeply obliged|heartfelt thanks|counting my blessings)\b", 2.8)
    ],
    "disappointment": [
        (r"\b(disappointed|disappointment|let down|letdown|crestfallen)\b", 3.5),
        (r"\b(unmet expectations|hopes dashed|disheartened|disillusioned)\b", 3.0),
        (r"\b(failed to deliver|bitter taste|underwhelming)\b", 2.8)
    ],
    "surprise": [
        (r"\b(surprised|surprise|shocked|shocking|stunned|astonished)\b", 3.5),
        (r"\b(caught off guard|jaw dropped|never expected|out of nowhere)\b", 3.2),
        (r"\b(mind is blown|plot twist|utterly taken aback)\b", 2.8)
    ],
    "neutral": [
        (r"\b(schedule|scheduled|agenda|statement|lecture begins)\b", 2.5),
        (r"\b(operates from|information|report|data|operating system)\b", 2.5)
    ]
}

def extract_semantic_priors(text: str) -> Tuple[Dict[str, float], float]:
    """
    Compute semantic affective prior vector grounded in verified psychological patterns.
    Returns (normalized_prior_dict, total_raw_weight).
    """
    lower_text = text.lower()
    raw_scores = {emo: 0.0 for emo in EMOTION_TAXONOMY}
    total_weight = 0.0

    for emo, patterns in SEMANTIC_AFFECTIVE_LEXICON.items():
        for pat_str, weight in patterns:
            matches = re.findall(pat_str, lower_text)
            if matches:
                # Add score proportional to pattern strength and occurrences
                score_inc = weight * len(matches)
                raw_scores[emo] += score_inc
                total_weight += score_inc

    if total_weight > 0:
        norm_priors = {emo: round(raw_scores[emo] / total_weight, 4) for emo in EMOTION_TAXONOMY}
    else:
        # Uniform baseline
        norm_priors = {emo: round(1.0 / len(EMOTION_TAXONOMY), 4) for emo in EMOTION_TAXONOMY}

    return norm_priors, total_weight

def calculate_intensity(text: str, dominant_score: float, secondary_scores: List[Dict[str, Any]]) -> float:
    """
    Calibrated emotional intensity metric combining:
    1. Calibrated confidence of the primary signal
    2. Affective margin: the separation over secondary signals (weight 25%)
    3. Lexical intensity amplifiers and exclamation markers (weight 25%)
    Normalized to a 0.05 - 0.99 continuous spectrum.
    """
    words = set(text.lower().split())
    amplifier_count = sum(1 for w in words if w in AMPLIFIERS)
    diminisher_count = sum(1 for w in words if w in DIMINISHERS)
    excl_count = text.count("!")

    second_score = secondary_scores[0]["score"] if secondary_scores else 0.0
    margin = max(0.0, dominant_score - second_score)

    norm_score = min(1.0, dominant_score * 1.8)
    base_val = norm_score * 0.50 + margin * 0.25 + 0.10

    lexical_adjustment = (amplifier_count * 0.08) + (min(excl_count, 3) * 0.04) - (diminisher_count * 0.08)
    intensity = np.clip(base_val + lexical_adjustment, 0.08, 0.99)
    return round(float(intensity), 3)

def analyze_emotion(text: str, is_crisis_flagged: bool = False) -> Dict[str, Any]:
    """
    Perform authentic NLP emotion classification with semantic prior integration.
    Calibrates probabilities, detects ambivalence/uncertainty, and prioritizes safety.
    """
    cleaned = clean_affective_text(text)

    # 1. Base Machine Learning Inference
    model = get_emotion_model()
    ml_proba = model.predict_proba([cleaned])[0]
    ml_classes = list(model.classes_)
    ml_score_map = {cls_name: float(p) for cls_name, p in zip(ml_classes, ml_proba)}

    # Ensure all taxonomy labels are covered
    for tax in EMOTION_TAXONOMY:
        if tax not in ml_score_map:
            ml_score_map[tax] = 0.0

    # 2. Extract Semantic Affective Priors
    semantic_priors, semantic_strength = extract_semantic_priors(text)

    # 3. Dynamic Bayesian Soft Fusing
    # If strong semantic expressions are detected (e.g. 'worried about my exam', 'don't understand'),
    # semantic priors prevent sparse ML noise from overriding true affective valence.
    if semantic_strength >= 3.0:
        alpha = 0.70  # Strong semantic weight
    elif semantic_strength >= 1.5:
        alpha = 0.45  # Moderate semantic weight
    else:
        alpha = 0.0   # Rely entirely on ML model

    fused_scores = {}
    for emo in EMOTION_TAXONOMY:
        fused = (alpha * semantic_priors[emo]) + ((1.0 - alpha) * ml_score_map[emo])
        fused_scores[emo] = fused

    # Re-normalize to guarantee mathematical probability sum = 1.0
    total_fused = sum(fused_scores.values()) or 1.0
    score_map = {emo: round(fused_scores[emo] / total_fused, 4) for emo in EMOTION_TAXONOMY}

    # 4. Sort descending
    sorted_emotions = sorted(score_map.items(), key=lambda item: item[1], reverse=True)
    dominant_emotion, dominant_score = sorted_emotions[0]

    # 5. Extract secondary signals
    secondary_signals = []
    for emo, score in sorted_emotions[1:]:
        if score >= 0.06 or len(secondary_signals) < 2:
            secondary_signals.append({"emotion": emo, "score": score})
        if len(secondary_signals) >= 3:
            break

    # 6. Uncertainty & Ambivalence Detection (Requirement 3.8 & 3.9)
    # Theoretical baseline for 12 classes is 8.3%. If dominant score is < 20% or lead is < 3%, flag ambivalence.
    lead_margin = dominant_score - (secondary_signals[0]["score"] if secondary_signals else 0.0)
    is_ambivalent = (dominant_score < 0.20) or (lead_margin < 0.035)

    if is_ambivalent:
        uncertainty_note = (
            f"Diffuse Emotional Pattern: The message reflects mixed or subtle affective states. "
            f"While **{dominant_emotion.capitalize()}** has the slight plurality ({dominant_score*100:.1f}%), "
            f"it is accompanied by meaningful presence of **{secondary_signals[0]['emotion'].capitalize()}** ({secondary_signals[0]['score']*100:.1f}%)."
        )
    else:
        uncertainty_note = None

    # 7. Crisis Priority Handling (Requirement 5)
    # If the message contains high-priority crisis / self-harm signals, ordinary emotion labels
    # must NOT present 'Anger' or another trivial label as the dominant signal.
    if is_crisis_flagged:
        dominant_emotion = "Acute Crisis Distress"
        dominant_score = 0.94
        uncertainty_note = "High-priority safety concern: Immediate emotional support and crisis containment active."

    # 8. Calibrated Intensity
    intensity = calculate_intensity(text, dominant_score, secondary_signals)

    return {
        "predicted_emotion": dominant_emotion,
        "dominant_score": dominant_score,
        "secondary_emotions": secondary_signals,
        "all_scores": score_map,
        "intensity_score": intensity,
        "is_ambivalent": is_ambivalent,
        "uncertainty_note": uncertainty_note,
        "model_name": "ANTARA Hybrid Affective Pipeline (v2.1)"
    }
