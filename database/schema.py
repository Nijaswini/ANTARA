"""
ANTARA - Database Schema Definition
"""

SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS sessions (
    session_id TEXT PRIMARY KEY,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_active TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    total_analyses INTEGER DEFAULT 0
);

CREATE TABLE IF NOT EXISTS analyses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    session_id TEXT NOT NULL,
    input_text TEXT NOT NULL,
    input_snippet TEXT NOT NULL,
    input_length INTEGER NOT NULL,
    predicted_emotion TEXT NOT NULL,
    dominant_score REAL NOT NULL,
    secondary_emotions_json TEXT NOT NULL,
    all_scores_json TEXT NOT NULL,
    context_theme TEXT NOT NULL,
    context_indicators_json TEXT NOT NULL,
    context_confidence REAL NOT NULL,
    safety_level TEXT NOT NULL,
    safety_flags_json TEXT NOT NULL,
    intensity_score REAL NOT NULL,
    supportive_response TEXT NOT NULL,
    model_name TEXT NOT NULL,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (session_id) REFERENCES sessions(session_id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS safety_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    session_id TEXT NOT NULL,
    safety_level TEXT NOT NULL,
    flags_json TEXT NOT NULL,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_analyses_session ON analyses(session_id);
CREATE INDEX IF NOT EXISTS idx_analyses_timestamp ON analyses(timestamp);
CREATE INDEX IF NOT EXISTS idx_analyses_emotion ON analyses(predicted_emotion);
"""
