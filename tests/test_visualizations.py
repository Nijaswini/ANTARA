"""
Unit tests for ANTARA Visualization Suite
Verifies Plotly chart generation, empty data resilience, and layout parameters.
"""
import pytest
import plotly.graph_objects as go
from components.charts import (
    create_emotion_donut_chart,
    create_emotion_comparison_bar,
    create_intensity_gauge,
    create_emotion_radar_chart,
    create_timeline_chart
)

def test_donut_chart_generation():
    scores = {"joy": 0.65, "surprise": 0.20, "neutral": 0.15}
    fig = create_emotion_donut_chart(scores)
    assert isinstance(fig, go.Figure)
    assert len(fig.data) > 0

def test_comparison_bar_chart():
    scores = {"joy": 0.5, "sadness": 0.1, "anger": 0.05, "fear": 0.35}
    fig = create_emotion_comparison_bar(scores, highlight_emotion="joy")
    assert isinstance(fig, go.Figure)
    assert len(fig.data) > 0

def test_intensity_gauge():
    fig = create_intensity_gauge(0.85, "joy")
    assert isinstance(fig, go.Figure)

def test_radar_chart():
    scores = {"joy": 0.4, "sadness": 0.2, "anger": 0.1, "fear": 0.3}
    fig = create_emotion_radar_chart(scores)
    assert isinstance(fig, go.Figure)

def test_timeline_empty_handling():
    """Ensure timeline gracefully returns a valid figure without error when empty."""
    fig = create_timeline_chart([])
    assert isinstance(fig, go.Figure)

def test_timeline_populated():
    records = [
        {"predicted_emotion": "joy", "dominant_score": 0.8, "intensity_score": 0.7, "input_snippet": "test 1"},
        {"predicted_emotion": "fear", "dominant_score": 0.6, "intensity_score": 0.5, "input_snippet": "test 2"}
    ]
    fig = create_timeline_chart(records)
    assert isinstance(fig, go.Figure)
    assert len(fig.data) == 2 # probability line + intensity line
