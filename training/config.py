"""
ANTARA - Training Configuration
Hyperparameters, data splits, and model reproducibility settings.
"""
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
MODELS_DIR = BASE_DIR / "models"

# Reproducibility
RANDOM_SEED = 42

# Training Parameters
TEST_SIZE = 0.20
CV_FOLDS = 5
MAX_FEATURES = 12000
NGRAM_RANGE = (1, 3)
SUBLINEAR_TF = True
CLASSIFIER_C = 2.5
MAX_ITER = 1000

# File Paths
DATASET_CORPUS_FILE = DATA_DIR / "training_corpus.json"
DATASET_METADATA_FILE = DATA_DIR / "dataset_metadata.json"
EMOTION_MODEL_FILE = MODELS_DIR / "antara_emotion_model.joblib"
EVALUATION_METRICS_FILE = MODELS_DIR / "evaluation_metrics.json"
SAFETY_MODEL_FILE = MODELS_DIR / "antara_safety_model.joblib"
SAFETY_METRICS_FILE = MODELS_DIR / "safety_metrics.json"
