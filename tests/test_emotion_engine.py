"""
Unit tests for ANTARA Emotion Engine
Validates model loading, prediction schemas, probability constraints, and intensity calculation.
"""
import pytest
from core.emotion_engine import analyze_emotion, calculate_intensity, get_emotion_model
from utils.validators import validate_input_text

def test_model_loading():
    """Verify emotion model pipeline loads properly."""
    model = get_emotion_model()
    assert model is not None
    assert hasattr(model, "predict_proba")

def test_emotion_prediction_structure():
    """Verify inference returns all required fields and valid schema."""
    text = "I won the university hackathon and I feel so thrilled and joyful!"
    res = analyze_emotion(text)

    assert "predicted_emotion" in res
    assert "dominant_score" in res
    assert "secondary_emotions" in res
    assert "all_scores" in res
    assert "intensity_score" in res
    assert "model_name" in res

    # Dominant emotion should be joyful
    assert res["predicted_emotion"] in ["joy", "surprise", "gratitude"]
    assert 0.0 <= res["dominant_score"] <= 1.0

def test_probabilities_sum_to_one():
    """Mathematical verification: all class probabilities must sum to 1.0."""
    text = "I am really struggling with these exam concepts and feeling frustrated."
    res = analyze_emotion(text)

    total_prob = sum(res["all_scores"].values())
    assert pytest.approx(total_prob, abs=1e-2) == 1.0

def test_intensity_bounds():
    """Ensure intensity metric remains within 0.0 to 1.0 continuous spectrum."""
    text = "I am deeply and utterly furious right now! This is completely unacceptable!"
    res = analyze_emotion(text)
    intensity = res["intensity_score"]

    assert 0.0 <= intensity <= 1.0
    # Strong amplifiers and exclamations should elevate intensity
    assert intensity > 0.40

def test_input_validation():
    """Verify input validator flags boundary violations."""
    # Empty
    assert not validate_input_text("").is_valid
    # Whitespace only
    assert not validate_input_text("    \n\t  ").is_valid
    # Single letter
    assert not validate_input_text("a").is_valid
    # Valid sentence
    valid_res = validate_input_text("Feeling peaceful today.")
    assert valid_res.is_valid
    assert valid_res.cleaned_text == "Feeling peaceful today."
