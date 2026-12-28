"""
ANTARA - Database Access Layer
Robust, thread-safe SQLite operations for session and analysis persistence.
"""
import sqlite3
import json
import logging
from datetime import datetime
from typing import List, Dict, Any, Optional
from config.settings import DB_PATH
from database.schema import SCHEMA_SQL

logger = logging.getLogger("antara.database")

_DB_INITIALIZED = False

def get_connection() -> sqlite3.Connection:
    """Return a configured SQLite connection with row factory enabled."""
    global _DB_INITIALIZED
    conn = sqlite3.connect(str(DB_PATH), check_same_thread=False)
    conn.row_factory = sqlite3.Row
    if not _DB_INITIALIZED:
        try:
            conn.executescript(SCHEMA_SQL)
            conn.commit()
            _DB_INITIALIZED = True
        except Exception as e:
            logger.error("Auto init error: %s", str(e))
    return conn

def init_db() -> None:
    """Initialize database tables and indexes."""
    try:
        with get_connection() as conn:
            conn.executescript(SCHEMA_SQL)
            conn.commit()
            logger.info("ANTARA Database initialized successfully at %s", DB_PATH)
    except Exception as e:
        logger.error("Error initializing database: %s", str(e))
        raise

def ensure_session(session_id: str) -> None:
    """Ensure a session record exists; update activity timestamp."""
    try:
        with get_connection() as conn:
            conn.execute(
                """
                INSERT INTO sessions (session_id, created_at, last_active, total_analyses)
                VALUES (?, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP, 0)
                ON CONFLICT(session_id) DO UPDATE SET
                    last_active = CURRENT_TIMESTAMP
                """,
                (session_id,)
            )
            conn.commit()
    except Exception as e:
        logger.error("Failed to ensure session %s: %s", session_id, str(e))

def save_analysis(record: Dict[str, Any]) -> int:
    """
    Save an analysis record and update session metrics.
    Returns the inserted record ID.
    """
    session_id = record.get("session_id", "default_session")
    ensure_session(session_id)

    raw_text = record.get("input_text", "")
    # Create safe snippet (first 80 chars) for display
    snippet = (raw_text[:77] + "...") if len(raw_text) > 80 else raw_text

    query = """
    INSERT INTO analyses (
        session_id, input_text, input_snippet, input_length,
        predicted_emotion, dominant_score, secondary_emotions_json,
        all_scores_json, context_theme, context_indicators_json,
        context_confidence, safety_level, safety_flags_json,
        intensity_score, supportive_response, model_name, timestamp
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP)
    """

    params = (
        session_id,
        raw_text,
        snippet,
        len(raw_text),
        record.get("predicted_emotion", "neutral"),
        float(record.get("dominant_score", 0.0)),
        json.dumps(record.get("secondary_emotions", [])),
        json.dumps(record.get("all_scores", {})),
        record.get("context_theme", "General emotional expression"),
        json.dumps(record.get("context_indicators", [])),
        float(record.get("context_confidence", 0.0)),
        record.get("safety_level", "No clear safety signal detected"),
        json.dumps(record.get("safety_flags", [])),
        float(record.get("intensity_score", 0.0)),
        record.get("supportive_response", ""),
        record.get("model_name", "ANTARA Hybrid Engine")
    )

    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(query, params)
            record_id = cursor.lastrowid
            # Increment session count
            conn.execute(
                "UPDATE sessions SET total_analyses = total_analyses + 1, last_active = CURRENT_TIMESTAMP WHERE session_id = ?",
                (session_id,)
            )
            # Log safety if non-standard
            safety_lvl = record.get("safety_level", "")
            if safety_lvl != "No clear safety signal detected":
                conn.execute(
                    "INSERT INTO safety_logs (session_id, safety_level, flags_json) VALUES (?, ?, ?)",
                    (session_id, safety_lvl, json.dumps(record.get("safety_flags", [])))
                )
            conn.commit()
            return record_id
    except Exception as e:
        logger.error("Error saving analysis record: %s", str(e))
        raise

def get_recent_analyses(limit: int = 50, session_id: Optional[str] = None) -> List[Dict[str, Any]]:
    """Retrieve recent analysis records optionally filtered by session."""
    try:
        with get_connection() as conn:
            if session_id:
                cursor = conn.execute(
                    "SELECT * FROM analyses WHERE session_id = ? ORDER BY id DESC LIMIT ?",
                    (session_id, limit)
                )
            else:
                cursor = conn.execute(
                    "SELECT * FROM analyses ORDER BY id DESC LIMIT ?",
                    (limit,)
                )
            rows = cursor.fetchall()
            results = []
            for r in rows:
                item = dict(r)
                item["secondary_emotions"] = json.loads(item["secondary_emotions_json"])
                item["all_scores"] = json.loads(item["all_scores_json"])
                item["context_indicators"] = json.loads(item["context_indicators_json"])
                item["safety_flags"] = json.loads(item["safety_flags_json"])
                results.append(item)
            return results
    except Exception as e:
        logger.error("Error fetching analyses: %s", str(e))
        return []

def get_session_stats(session_id: Optional[str] = None) -> Dict[str, Any]:
    """Calculate session-level aggregates directly from stored records."""
    try:
        with get_connection() as conn:
            filter_sql = "WHERE session_id = ?" if session_id else ""
            params = (session_id,) if session_id else ()

            # Count & dominant emotion
            c_cursor = conn.execute(f"SELECT COUNT(*) as total FROM analyses {filter_sql}", params)
            total = c_cursor.fetchone()["total"]

            if total == 0:
                return {
                    "total": 0,
                    "dominant_overall": None,
                    "emotion_counts": {},
                    "average_intensity": 0.0,
                    "safety_concerns_count": 0
                }

            # Frequency by emotion
            e_cursor = conn.execute(
                f"""
                SELECT predicted_emotion, COUNT(*) as count 
                FROM analyses {filter_sql} 
                GROUP BY predicted_emotion 
                ORDER BY count DESC
                """,
                params
            )
            emotion_counts = {row["predicted_emotion"]: row["count"] for row in e_cursor.fetchall()}
            dominant_overall = next(iter(emotion_counts)) if emotion_counts else "None"

            # Average intensity
            i_cursor = conn.execute(
                f"SELECT AVG(intensity_score) as avg_intensity FROM analyses {filter_sql}",
                params
            )
            avg_intensity = i_cursor.fetchone()["avg_intensity"] or 0.0

            # Safety signals count
            s_cursor = conn.execute(
                f"""
                SELECT COUNT(*) as safety_count 
                FROM analyses {filter_sql} 
                {"AND" if session_id else "WHERE"} safety_level != 'No clear safety signal detected'
                """,
                params
            )
            safety_count = s_cursor.fetchone()["safety_count"]

            return {
                "total": total,
                "dominant_overall": dominant_overall,
                "emotion_counts": emotion_counts,
                "average_intensity": round(avg_intensity, 3),
                "safety_concerns_count": safety_count
            }
    except Exception as e:
        logger.error("Error computing session stats: %s", str(e))
        return {
            "total": 0,
            "dominant_overall": None,
            "emotion_counts": {},
            "average_intensity": 0.0,
            "safety_concerns_count": 0
        }

def get_timeline_data(session_id: Optional[str] = None, limit: int = 100) -> List[Dict[str, Any]]:
    """Retrieve chronologically ordered analysis records for timeline visualization."""
    try:
        with get_connection() as conn:
            if session_id:
                cursor = conn.execute(
                    """
                    SELECT id, timestamp, predicted_emotion, dominant_score, intensity_score, input_snippet, context_theme
                    FROM analyses 
                    WHERE session_id = ? 
                    ORDER BY id ASC 
                    LIMIT ?
                    """,
                    (session_id, limit)
                )
            else:
                cursor = conn.execute(
                    """
                    SELECT id, timestamp, predicted_emotion, dominant_score, intensity_score, input_snippet, context_theme
                    FROM analyses 
                    ORDER BY id ASC 
                    LIMIT ?
                    """,
                    (limit,)
                )
            return [dict(r) for r in cursor.fetchall()]
    except Exception as e:
        logger.error("Error retrieving timeline data: %s", str(e))
        return []

def get_safety_summary() -> Dict[str, Any]:
    """Retrieve safety incident metrics."""
    try:
        with get_connection() as conn:
            cursor = conn.execute(
                """
                SELECT safety_level, COUNT(*) as count 
                FROM analyses 
                GROUP BY safety_level
                """
            )
            distribution = {row["safety_level"]: row["count"] for row in cursor.fetchall()}
            total_logs = conn.execute("SELECT COUNT(*) as c FROM safety_logs").fetchone()["c"]
            return {
                "distribution": distribution,
                "total_flagged": total_logs
            }
    except Exception as e:
        logger.error("Error retrieving safety summary: %s", str(e))
        return {"distribution": {}, "total_flagged": 0}

def clear_session_history(session_id: Optional[str] = None) -> int:
    """
    Clear analysis history for privacy and reset.
    Returns number of deleted rows.
    """
    try:
        with get_connection() as conn:
            if session_id:
                res = conn.execute("DELETE FROM analyses WHERE session_id = ?", (session_id,))
                conn.execute("DELETE FROM safety_logs WHERE session_id = ?", (session_id,))
                conn.execute("UPDATE sessions SET total_analyses = 0 WHERE session_id = ?", (session_id,))
            else:
                res = conn.execute("DELETE FROM analyses")
                conn.execute("DELETE FROM safety_logs")
                conn.execute("DELETE FROM sessions")
            conn.commit()
            return res.rowcount
    except Exception as e:
        logger.error("Error clearing history: %s", str(e))
        return 0
