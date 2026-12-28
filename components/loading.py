"""
ANTARA - Loading Component
Polished loading and inference spinner.
"""
import streamlit as st
from config.constants import COLORS

def render_processing_indicator():
    """Context manager or placeholder for inference processing."""
    return st.spinner("ANTARA NLP Engine analyzing affective signals and safety patterns...")
