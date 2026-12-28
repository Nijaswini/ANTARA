"""
ANTARA - Application Settings and Path Configurations
"""
import os
from pathlib import Path

# Base Paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
MODELS_DIR = BASE_DIR / "models"
DATABASE_DIR = BASE_DIR / "database"
STYLES_DIR = BASE_DIR / "styles"
ASSETS_DIR = BASE_DIR / "assets"
DOCS_DIR = BASE_DIR / "docs"

# Ensure runtime directories exist
DATA_DIR.mkdir(parents=True, exist_ok=True)
MODELS_DIR.mkdir(parents=True, exist_ok=True)
DATABASE_DIR.mkdir(parents=True, exist_ok=True)
STYLES_DIR.mkdir(parents=True, exist_ok=True)
ASSETS_DIR.mkdir(parents=True, exist_ok=True)
DOCS_DIR.mkdir(parents=True, exist_ok=True)

# Database
DB_PATH = DATABASE_DIR / "antara.db"

# Model Artifact Paths
EMOTION_MODEL_PATH = MODELS_DIR / "antara_emotion_model.joblib"
EMOTION_METRICS_PATH = MODELS_DIR / "evaluation_metrics.json"
DATASET_METADATA_PATH = DATA_DIR / "dataset_metadata.json"
SAFETY_CLASSIFIER_PATH = MODELS_DIR / "antara_safety_model.joblib"

# Model Hyperparameters & Inference Configuration
RANDOM_SEED = 42
MAX_INPUT_LENGTH = 1500
CONFIDENCE_THRESHOLD = 0.15

# UI Settings
PAGE_TITLE = "ANTARA | Emotional Intelligence Platform"
PAGE_ICON = "🌱"
LAYOUT = "wide"
INITIAL_SIDEBAR_STATE = "expanded"
