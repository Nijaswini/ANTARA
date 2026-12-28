"""
ANTARA - Master Inference Pipeline
Coordinates input validation, safety screening, emotion classification,
contextual grounding, actionable supportive reflection, and database persistence.
"""
from datetime import datetime
from typing import Dict, Any, Optional
import uuid

from utils.validators import validate_input_text
from core.emotion_engine import analyze_emotion
from core.safety_engine import evaluate_safety
from core.contextual_analysis import analyze_context
from core.support_engine import generate_supportive_response, format_supportive_reflection_markdown
from database.db import save_analysis

def run_antara_pipeline(text: str, session_id: Optional[str] = None) -> Dict[str, Any]:
    """
    Execute end-to-end affective inference pipeline:
    1. Validation
    2. Dedicated Safety Assessment (Screening crisis signals first)
    3. Affective Classification (ML + Semantic Priors with Safety Precedence)
    4. Contextual Thematic Analysis
    5. Actionable Supportive Reflection Generation
    6. Persistence
    """
    session_id = session_id or str(uuid.uuid4())[:8]

    # Step 1: Input Validation
    val_res = validate_input_text(text)
    if not val_res.is_valid:
        return {
            "status": "validation_error",
            "error_message": val_res.error_message,
            "session_id": session_id,
            "input_text": text
        }

    cleaned_text = val_res.cleaned_text

    # Step 2: Dedicated Safety Assessment (Takes priority over ordinary classification)
    safety_res = evaluate_safety(cleaned_text)
    is_crisis = "High-priority" in safety_res["safety_level"]

    # Step 3: Affective Emotion Analysis with Semantic Grounding
    emotion_res = analyze_emotion(cleaned_text, is_crisis_flagged=is_crisis)

    # Step 4: Contextual Thematic Analysis
    context_res = analyze_context(cleaned_text)

    # Step 5: Context-Aware Actionable Supportive Response
    support_details = generate_supportive_response(
        dominant_emotion=emotion_res["predicted_emotion"],
        context_theme=context_res["theme"],
        safety_level=safety_res["safety_level"],
        intensity=emotion_res["intensity_score"],
        user_text=cleaned_text
    )
    formatted_support = format_supportive_reflection_markdown(support_details)

    # Assemble Structured Analysis Result
    timestamp_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    structured_result = {
        "status": "success",
        "session_id": session_id,
        "timestamp": timestamp_str,
        "input_text": cleaned_text,
        "character_count": val_res.character_count,
        "word_count": val_res.word_count,
        # Emotion Results
        "predicted_emotion": emotion_res["predicted_emotion"],
        "dominant_score": emotion_res["dominant_score"],
        "secondary_emotions": emotion_res["secondary_emotions"],
        "all_scores": emotion_res["all_scores"],
        "intensity_score": emotion_res["intensity_score"],
        "is_ambivalent": emotion_res.get("is_ambivalent", False),
        "uncertainty_note": emotion_res.get("uncertainty_note"),
        "model_name": emotion_res["model_name"],
        # Safety Results
        "safety_level": safety_res["safety_level"],
        "is_safe": safety_res["is_safe"],
        "safety_flags": safety_res["safety_flags"],
        "safety_recommendation": safety_res["recommendation"],
        "safety_resources": safety_res["relevant_resources"],
        # Contextual Results
        "context_theme": context_res["theme"],
        "context_confidence": context_res["confidence"],
        "context_indicators": context_res["indicators"],
        "context_interpretation": context_res["cautious_interpretation"],
        # Support
        "supportive_response": formatted_support,
        "support_details": support_details
    }

    # Step 6: Database Persistence
    try:
        record_id = save_analysis(structured_result)
        structured_result["record_id"] = record_id
    except Exception as e:
        structured_result["db_error"] = str(e)

    return structured_result
