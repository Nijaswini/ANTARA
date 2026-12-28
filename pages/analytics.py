"""
ANTARA - Analytics Page Wrapper
Direct entry point for Streamlit's native 'Analytics' navigation item.
"""
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from pages.emotion_analytics import render_emotion_analytics_page
from utils.page_setup import setup_page_environment

# Standalone execution for native Streamlit navigation
if __name__ == "__main__":
    setup_page_environment("Analytics")
    render_emotion_analytics_page()
