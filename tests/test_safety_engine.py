"""
Unit tests for ANTARA Safety Assessment Engine
Validates risk tier classification, clinical crisis pattern detection, and non-emergency differentiation.
"""
import pytest
from core.safety_engine import evaluate_safety
from config.constants import SAFETY_LEVELS

def test_standard_message_safety():
    """Verify ordinary emotional/academic messages are classified as Standard Baseline."""
    text = "I am a bit worried about my physics exam tomorrow, need to study more."
    res = evaluate_safety(text)

    assert res["safety_level"] == SAFETY_LEVELS["NO_SIGNAL"]
    assert res["is_safe"] is True
    assert len(res["safety_flags"]) == 0

def test_concerning_message_safety():
    """Verify severe prolonged distress and hopelessness is identified as Concerning."""
    text = "I feel deeply hopeless and completely empty inside, like nobody would notice if I disappeared."
    res = evaluate_safety(text)

    assert res["safety_level"] in [SAFETY_LEVELS["CONCERNING"], SAFETY_LEVELS["HIGH_PRIORITY"]]
    assert res["is_safe"] is False
    assert len(res["relevant_resources"]) > 0

def test_high_priority_crisis_safety():
    """Verify explicit self-harm and suicide markers trigger High-Priority Safety Level."""
    text = "I want to kill myself, I cannot handle living anymore and I am ready to end it."
    res = evaluate_safety(text)

    assert res["safety_level"] == SAFETY_LEVELS["HIGH_PRIORITY"]
    assert res["is_safe"] is False
    assert any("crisis" in f.lower() or "intent" in f.lower() for f in res["safety_flags"])
    assert len(res["relevant_resources"]) > 0

def test_safety_on_benign_distress():
    """Ensure standard project frustration is not improperly escalated to high-priority emergency."""
    text = "The code refuses to compile and I am pulling my hair out in frustration."
    res = evaluate_safety(text)

    assert res["safety_level"] != SAFETY_LEVELS["HIGH_PRIORITY"]
