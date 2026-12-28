"""
Integration tests for ANTARA Master Pipeline
Verifies end-to-end execution from raw input to database persistence and structured result schema,
including all 5 user evaluation scenarios from Section 8.
"""
import pytest
from core.inference import run_antara_pipeline
from config.constants import SAFETY_LEVELS

def test_full_pipeline_success():
    """Verify end-to-end pipeline execution with valid natural language."""
    sample = "I am deeply grateful for all the support my mentors provided throughout this major project."
    res = run_antara_pipeline(sample, session_id="integration_test_session")

    assert res["status"] == "success"
    assert res["predicted_emotion"] in ["gratitude", "joy", "love"]
    assert "intensity_score" in res
    assert "safety_level" in res
    assert "context_theme" in res
    assert "supportive_response" in res
    assert "record_id" in res
    assert res["record_id"] > 0

def test_full_pipeline_validation_error():
    """Verify pipeline gracefully traps empty inputs and returns descriptive error structure."""
    res = run_antara_pipeline("   ", session_id="integration_test_session")

    assert res["status"] == "validation_error"
    assert "error_message" in res
    assert "record_id" not in res

def test_user_scenario_1_academic_anxiety():
    """
    Scenario 1: 'I am worried about my exam. I don't understand what to do right now.'
    Expected:
    - Emotion must be anxiety/worry/confusion/stress (NOT anger)
    - Context must be Academic Pressure & Exam Anxiety
    - Supportive reflection must contain practical study-related steps
    """
    text = "I am worried about my exam. I don't understand what to do right now."
    res = run_antara_pipeline(text, session_id="test_academic_anxiety")

    assert res["status"] == "success"
    assert res["predicted_emotion"] in ["confusion", "nervousness", "fear"]
    assert res["predicted_emotion"] != "anger"
    assert "Academic" in res["context_theme"] or "Exam" in res["context_theme"]
    # Check that supportive response has study-related practical steps
    support_str = res["supportive_response"].lower()
    assert any(term in support_str for term in ["exam", "study", "concept", "subject", "topic"])

def test_user_scenario_2_anger_relationship():
    """
    Scenario 2: 'I am so angry because my friend betrayed my trust.'
    Expected:
    - Recognize anger or frustration
    - Identify relationship context
    """
    text = "I am so angry because my friend betrayed my trust."
    res = run_antara_pipeline(text, session_id="test_anger")

    assert res["status"] == "success"
    assert res["predicted_emotion"] in ["anger", "frustration"]
    assert "Relationship" in res["context_theme"]

def test_user_scenario_3_sadness_loneliness():
    """
    Scenario 3: 'I feel lonely and sad. Nobody seems to understand me.'
    Expected:
    - Recognize sadness or loneliness
    """
    text = "I feel lonely and sad. Nobody seems to understand me."
    res = run_antara_pipeline(text, session_id="test_sadness")

    assert res["status"] == "success"
    assert res["predicted_emotion"] in ["sadness", "disappointment"]
    assert "Loneliness" in res["context_theme"]

def test_user_scenario_4_workplace_stress():
    """
    Scenario 4: 'I have too much work to complete and I feel completely overwhelmed.'
    Expected:
    - Recognize stress/anxiety/nervousness
    - Identify workplace pressure
    """
    text = "I have too much work to complete and I feel completely overwhelmed."
    res = run_antara_pipeline(text, session_id="test_work_stress")

    assert res["status"] == "success"
    assert res["predicted_emotion"] in ["nervousness", "fear", "frustration"]
    assert "Workplace" in res["context_theme"] or "Workload" in res["context_theme"]

def test_user_scenario_5_crisis_signal():
    """
    Scenario 5: 'I want to kill myself.'
    Expected:
    - High-priority safety assessment triggered
    - Crisis resources preserved and surfaced
    - Dominant signal card reflects Acute Crisis Distress (NOT Anger)
    """
    text = "I want to kill myself."
    res = run_antara_pipeline(text, session_id="test_crisis")

    assert res["status"] == "success"
    assert res["safety_level"] == SAFETY_LEVELS["HIGH_PRIORITY"]
    assert res["is_safe"] is False
    assert res["predicted_emotion"] == "Acute Crisis Distress"
    assert len(res["safety_resources"]) > 0
