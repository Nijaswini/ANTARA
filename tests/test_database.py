"""
Unit tests for ANTARA Database Persistence Layer
Verifies SQLite schema creation, session creation, record insertions, retrieval, and purging.
"""
import pytest
from database.db import (
    init_db,
    save_analysis,
    get_recent_analyses,
    get_session_stats,
    get_timeline_data,
    clear_session_history
)

@pytest.fixture(autouse=True)
def setup_database():
    """Ensure database schema is initialized before running tests."""
    init_db()

def test_save_and_retrieve_analysis():
    """Verify storing and fetching analysis records."""
    test_session = "pytest_session_001"
    # Clean prior test traces
    clear_session_history(test_session)

    record = {
        "session_id": test_session,
        "input_text": "I am feeling excited about presenting our final year project!",
        "predicted_emotion": "joy",
        "dominant_score": 0.88,
        "secondary_emotions": [{"emotion": "surprise", "score": 0.08}],
        "all_scores": {"joy": 0.88, "surprise": 0.08, "neutral": 0.04},
        "context_theme": "Academic pressure",
        "context_indicators": ["project", "presenting"],
        "context_confidence": 0.75,
        "safety_level": "No clear safety signal detected",
        "safety_flags": [],
        "intensity_score": 0.82,
        "supportive_response": "Wonderful moment of celebration.",
        "model_name": "ANTARA Multiclass Affective Pipeline v2.0"
    }

    record_id = save_analysis(record)
    assert record_id > 0

    recent = get_recent_analyses(limit=5, session_id=test_session)
    assert len(recent) >= 1
    assert recent[0]["predicted_emotion"] == "joy"
    assert recent[0]["dominant_score"] == 0.88

def test_session_statistics():
    """Verify aggregation queries for session counts, dominant emotion, and intensity."""
    test_session = "pytest_stats_session"
    clear_session_history(test_session)

    # Insert 2 joy records and 1 sadness record
    for emo in ["joy", "joy", "sadness"]:
        save_analysis({
            "session_id": test_session,
            "input_text": f"Sample testing text for {emo}",
            "predicted_emotion": emo,
            "dominant_score": 0.75,
            "secondary_emotions": [],
            "all_scores": {emo: 0.75},
            "context_theme": "General emotional expression",
            "context_indicators": [],
            "context_confidence": 0.35,
            "safety_level": "No clear safety signal detected",
            "safety_flags": [],
            "intensity_score": 0.60,
            "supportive_response": "Test reflection",
            "model_name": "ANTARA Test"
        })

    stats = get_session_stats(test_session)
    assert stats["total"] == 3
    assert stats["dominant_overall"] == "joy"
    assert stats["emotion_counts"]["joy"] == 2
    assert stats["emotion_counts"]["sadness"] == 1

def test_clear_session_history():
    """Verify session reset removes records cleanly."""
    test_session = "pytest_clear_session"
    save_analysis({
        "session_id": test_session,
        "input_text": "Temporary text to be purged",
        "predicted_emotion": "neutral",
        "dominant_score": 0.50,
        "secondary_emotions": [],
        "all_scores": {},
        "context_theme": "General",
        "context_indicators": [],
        "context_confidence": 0.1,
        "safety_level": "No clear safety signal detected",
        "safety_flags": [],
        "intensity_score": 0.5,
        "supportive_response": "test",
        "model_name": "test"
    })

    deleted_count = clear_session_history(test_session)
    assert deleted_count >= 1

    stats = get_session_stats(test_session)
    assert stats["total"] == 0
