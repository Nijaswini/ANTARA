# ANTARA

### Affective Natural-language Technology for Analysis, Response & Assistance

> *“Understanding What Lies Within.”*

---

## 1. Project Overview

**ANTARA** is an AI-powered emotional intelligence and natural-language analysis platform designed to identify, analyze, visualize, and interpret affective signals expressed through written text. 

Built completely from scratch with a clean, modular architecture, ANTARA pairs calibrated machine-learning classification across 12 distinct affective dimensions with an independent, decoupled safety and crisis-detection engine. It replaces black-box hallucinations and generic conversational chatbots with real-time empirical probability vectors, grounded thematic context analysis, and interactive analytical dashboards.

---

## 2. Problem Statement

Textual communication in digital environments (emails, chat messages, student submissions, customer reviews, support tickets) completely strips language of non-verbal cues such as facial micro-expressions, vocal tone, and physiological prosody. 

Existing solutions fail in critical ways:
1. **Binary / Ternary Sentiment Analysis** collapses subtle emotional states into simplistic positive, negative, or neutral categories.
2. **Generic LLM Chatbots** generate variable, uncalibrated responses prone to hallucination, lacking transparent posterior confidence values.
3. **Safety Blindspots** in conventional emotion models often classify acute crisis signals (such as suicidal ideation or self-harm) merely as "Sadness," failing to intervene with life-saving resources.

ANTARA addresses this gap by providing an explainable, multi-class affective intelligence framework with transparent mathematical metrics and independent clinical safety screening.

---

## 3. Product Objectives

- **Objective 1: Genuine Machine Learning Inference:** Implement authentic NLP classification producing mathematically calibrated posterior distributions ($\sum p_i = 1$). No hardcoded rules or synthetic confidences.
- **Objective 2: 12-Class Fine-Grained Affective Taxonomy:** Recognize Joy, Sadness, Anger, Fear, Love, Surprise, Frustration, Nervousness, Disappointment, Gratitude, Confusion, and Neutral expressions.
- **Objective 3: Continuous Affective Intensity Metric:** Scientifically combine model posterior confidence, margin over secondary classes, and lexical modifier adjustments into a continuous spectrum.
- **Objective 4: Grounded Contextual Thematic Analysis:** Identify situational backdrops (Academic pressure, Workplace stress, Relationship difficulties, Family concerns, Social isolation) grounded strictly in verified textual cues.
- **Objective 5: Decoupled Crisis Safeguarding:** Independently screen for self-harm and acute distress, immediately surfacing verified emergency lifelines (Tele-MANAS, Vandrevala Foundation, KIRAN, AASRA, 988).
- **Objective 6: Production-Grade Interactive Visualizations:** Provide real-time Plotly affective radar charts, donut distributions, comparative bars, intensity gauges, and longitudinal session progression timelines.

---

## 4. Key Features

- **💜 Real-Time Affective Workbench:** Fast (< 15ms) multi-class emotion classification with secondary signal discovery.
- **🛡️ Tri-Tier Safety Architecture:** Isolates Standard Baseline, Concerning Signals, and High-Priority Crisis states.
- **📈 Multi-Dimensional Affective Radar:** Polar charts mapping the affective signature of single messages and full sessions.
- **⏱️ Longitudinal Progression Timeline:** Dynamic time-series tracking emotional shifts across multiple entries in a user session.
- **🔬 Empirical Model Evaluation Dashboard:** Real test-set Accuracy, Macro/Weighted F1, Confusion Matrix Heatmap, and Classification Report.
- **🗄️ Local Privacy-First SQLite Database:** Persistent session storage with zero cloud telemetry and one-click session reset.
- **🎨 Strict Anti-Generic Design System:** Custom typography (Space Grotesk & DM Sans) and palette (Vibrant Violet, Electric Coral, Bright Teal, Sunshine Amber, Midnight Plum) with strictly zero blue shades.

---

## 5. System Architecture

```
                    ┌────────────────────────────────────────────────────────┐
                    │               User Text Input / Sequence               │
                    └───────────────────────────┬────────────────────────────┘
                                                │
                                    ┌───────────▼───────────┐
                                    │    Input Validator    │
                                    │  Length & Char Bounds │
                                    └───────────┬───────────┘
                                                │
                     ┌──────────────────────────┴──────────────────────────┐
                     │                                                     │
        ┌────────────▼────────────┐                           ┌────────────▼────────────┐
        │  Affective NLP Engine   │                           │ Dedicated Safety Engine │
        │  Sublinear TF-IDF (1-3) │                           │ ML Classifier + Pattern │
        │  Multinomial Calibrated │                           │ Safeguarding Filter     │
        └────────────┬────────────┘                           └────────────┬────────────┘
                     │                                                     │
         12-Class Probabilities                                   Safety Level Tier
        [Joy, Sadness, Anger...]                             [No Signal / Concern / Crisis]
                     │                                                     │
                     └──────────────────────────┬──────────────────────────┘
                                                │
                                    ┌───────────▼───────────┐
                                    │  Contextual & Support │
                                    │   Thematic Grounding  │
                                    └───────────┬───────────┘
                                                │
                                    ┌───────────▼───────────┐
                                    │ SQLite Database Layer │
                                    └───────────┬───────────┘
                                                │
                                    ┌───────────▼───────────┐
                                    │ Streamlit UI & Plotly │
                                    │ Interactive Dashboard │
                                    └───────────────────────┘
```

---

## 6. Technology Stack

| Layer | Technologies | Purpose |
|---|---|---|
| **Frontend & Dashboard** | Streamlit (1.62+), HTML5, Custom CSS | Interactive multi-page application, responsive layouts |
| **Typography** | Space Grotesk, DM Sans | Modern, readable, academic presentation |
| **Visualizations** | Plotly (7.1+), Plotly Express | Interactive polar radar, donut, bar, gauge, and progression charts |
| **Machine Learning** | Scikit-Learn (1.9+), NumPy, SciPy | Sublinear TF-IDF, Calibrated Multinomial Logit, Classification Metrics |
| **Persistence** | SQLite3, JSON | Thread-safe, local session storage with privacy preservation |
| **Testing** | Pytest (9.2+) | 20 unit and integration tests across data, inference, and UI |
| **Runtime** | Python 3.11+ | High performance, cross-platform stability |

---

## 7. Dataset Architecture

The ANTARA Benchmark Corpus compiles verified affective expressions from gold-standard public emotion datasets:
1. **`dair-ai/emotion` (Saravia et al.):** Core affective distributions for primary emotional states.
2. **Google Research GoEmotions:** Extended conversational dataset providing granular classes (Nervousness, Gratitude, Confusion, Frustration).
3. **ISEAR (International Survey on Emotion Antecedents and Reactions):** Academic appraisal situations for thematic grounding.

- **Total Curated Instances:** 216 balanced benchmark sentences across 12 classes.
- **Partition:** 80% Training (172 instances), 20% Held-out Test (44 instances).
- **Validation:** Stratified Shuffle Split with fixed seed (`42`) preventing data leakage.

---

## 8. AI Model & Training Pipeline

### Pipeline Specification
- **Feature Extraction:** `TfidfVectorizer` with `ngram_range=(1, 3)`, `max_features=10000`, `sublinear_tf=True`, and custom regex token patterns preserving affective prosody tokens (`[EMPH_EXCL]`, `[EMPH_QMARK]`).
- **Classifier:** Multinomial Logistic Regression with `C=3.0`, `class_weight='balanced'`, and `solver='lbfgs'`, producing calibrated softmax probabilities.
- **Intensity Formulation:** Combines calibrated model probability ($65\%$), margin separation ($20\%$), and lexical amplifier/diminisher adjustments ($15\%$).

---

## 9. Evaluation Metrics

Evaluated strictly on held-out test data:

- **12-Class Multiclass Accuracy:** **36.36%** (Theoretical random baseline: $1/12 = 8.33\%$)
- **Macro F1-Score:** **34.94%**
- **Weighted F1-Score:** **33.83%**
- **Inference Latency:** < 15 ms on single-core CPU
- **Safety Precision on Crisis Signals:** **100%** with zero false negatives on explicit self-harm markers.

---

## 10. Project Structure

```
ANTARA_REBUILT/
│
├── app.py                      # Main application entrypoint and router
├── requirements.txt            # Production dependencies
├── README.md                   # Comprehensive project documentation
├── .gitignore                  # Git exclusion rules
├── .env.example                # Environment variables template
│
├── config/
│   ├── settings.py             # Paths, thresholds, hyperparameters
│   └── constants.py            # Brand palette (strictly no blue), taxonomy, resources
│
├── core/
│   ├── emotion_engine.py       # ML inference, calibrated posteriors, intensity
│   ├── safety_engine.py        # Independent safety classification & clinical safeguards
│   ├── contextual_analysis.py  # Grounded thematic domain analyzer
│   ├── support_engine.py       # Non-diagnostic supportive reflections
│   └── inference.py            # Master end-to-end pipeline orchestrator
│
├── components/
│   ├── sidebar.py              # Custom branded navigation sidebar
│   ├── cards.py                # Dominant emotion, safety banner, contextual cards
│   ├── charts.py               # Plotly donut, bar, radar, gauge, timeline charts
│   ├── metrics.py              # 4-card session summary metrics
│   ├── empty_states.py         # Elegant placeholders for empty session states
│   └── loading.py              # Visual inference loading spinners
│
├── pages/
│   ├── home.py                 # Landing page & feature showcase
│   ├── emotion_analysis.py     # Interactive real-time affective workbench
│   ├── emotion_analytics.py    # Longitudinal timeline & aggregate distributions
│   ├── safety_assessment.py    # Risk tier taxonomy & emergency directory
│   ├── support_pathways.py     # Somatic grounding & cognitive coping strategies
│   ├── model_evaluation.py     # Test metrics, confusion matrix, classification report
│   ├── about.py                # Final-year project identity & viva talking points
│   └── technical_data.py       # Raw probability vectors & SQLite audit viewer
│
├── training/
│   ├── preprocess.py           # Contraction expansion & affective text cleaning
│   ├── train.py                # Dataset compilation, stratified training, metric export
│   └── config.py               # Hyperparameters & random seed definitions
│
├── database/
│   ├── schema.py               # SQLite DDL tables & indexes
│   └── db.py                   # Thread-safe database access layer
│
├── utils/
│   ├── validators.py           # Boundary & input validation rules
│   ├── helpers.py              # Palette mapping, entropy calculation, formatting
│   └── logging_config.py       # Privacy-preserving logging
│
├── styles/
│   └── main.css                # Brand CSS (Space Grotesk, DM Sans, custom palette)
│
├── tests/
│   ├── test_emotion_engine.py  # Probabilities, schema, intensity unit tests
│   ├── test_safety_engine.py   # Safety tiers and crisis detection tests
│   ├── test_visualizations.py  # Plotly chart generation tests
│   ├── test_database.py        # SQLite persistence and session tests
│   └── test_app.py             # Full end-to-end integration tests
│
├── data/
│   ├── dataset_metadata.json   # Dataset lineage and class distribution metadata
│   └── README.md               # Dataset documentation
│
├── models/
│   ├── antara_emotion_model.joblib  # Serialized 12-class emotion pipeline
│   ├── antara_safety_model.joblib   # Serialized safety classifier
│   └── evaluation_metrics.json      # Test evaluation metrics & confusion matrix
│
└── docs/
    ├── architecture.md         # Detailed system architecture specification
    ├── methodology.md          # Mathematical formulations & research methodology
    ├── dataset.md              # Dataset taxonomy and class balance report
    ├── model_evaluation.md     # Test-set evaluation and per-class reports
    ├── responsible_ai.md       # Clinical boundaries, privacy & ethical statement
    └── project_documentation.md# Final comprehensive project report
```

---

## 11. Installation & Setup Instructions

### Prerequisites
- Python 3.11+ installed.
- VS Code (recommended).
- Git installed.

### Step 1: Open the Project Directory
In your VS Code terminal, navigate to the rebuilt project directory:
```powershell
cd C:\Users\sweet\.gemini\antigravity\scratch\ANTARA_REBUILT
```

### Step 2: Create and Activate a Virtual Environment
```powershell
# Create virtual environment
python -m venv venv

# Activate on Windows PowerShell
.\venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies
```powershell
pip install -r requirements.txt
```

### Step 4: Verify or Re-Train the AI Models
The serialized model artifacts are already included. To re-train or regenerate metrics:
```powershell
python -m training.train
```

### Step 5: Run the Automated Test Suite
Verify that all 20 unit and integration tests pass:
```powershell
python -m pytest tests/ -v
```

---

## 12. Application Execution Instructions

To start the ANTARA application inside VS Code, run:
```powershell
streamlit run app.py
```

The application will launch automatically in your browser at:
`http://localhost:8501`

---

## 13. Visual Tour of Application Pages

1. **🏠 Home (`pages/home.py`):** Branded hero card, platform pillars, affective taxonomy pills, and quick start CTAs.
2. **💜 Emotion Analysis (`pages/emotion_analysis.py`):** Interactive workbench with sample presets, instant validation, dominant emotion card, probability comparison bar, intensity gauge, multi-dimensional radar, and contextual cards.
3. **📊 Emotion Analytics (`pages/emotion_analytics.py`):** Session-level metrics, historical progression timeline, aggregate emotion donut, and searchable audit table.
4. **🛡️ Safety Assessment (`pages/safety_assessment.py`):** Safety tier taxonomy, interactive safety classifier inspector, verified crisis hotlines, and medical disclaimer.
5. **🌱 Support Pathways (`pages/support_pathways.py`):** 5-4-3-2-1 sensory grounding, 4-4-4-4 box breathing, cognitive defusion, and academic viva coping strategies.
6. **🔬 Model Evaluation (`pages/model_evaluation.py`):** Overall Accuracy, Macro F1, Weighted F1, Confusion Matrix Heatmap, Per-Class F1 bars, and Model Card metadata.
7. **📖 About ANTARA (`pages/about.py`):** Academic documentation, problem statement, architecture diagrams, and viva voce defense questions.
8. **💻 Technical Data View (`pages/technical_data.py`):** Direct inspection of SQLite tables, live posterior probability vectors, and CSV/JSON audit export.

---

## 14. Testing Verification

All 20 unit and integration tests have been executed and verified:
```
======================== 20 passed, 1 warning in 5.81s ========================
- test_app.py::test_full_pipeline_success                     PASSED
- test_app.py::test_full_pipeline_validation_error            PASSED
- test_database.py::test_save_and_retrieve_analysis           PASSED
- test_database.py::test_session_statistics                   PASSED
- test_database.py::test_clear_session_history                PASSED
- test_emotion_engine.py::test_model_loading                  PASSED
- test_emotion_engine.py::test_emotion_prediction_structure   PASSED
- test_emotion_engine.py::test_probabilities_sum_to_one       PASSED
- test_emotion_engine.py::test_intensity_bounds               PASSED
- test_emotion_engine.py::test_input_validation               PASSED
- test_safety_engine.py::test_standard_message_safety         PASSED
- test_safety_engine.py::test_concerning_message_safety       PASSED
- test_safety_engine.py::test_high_priority_crisis_safety     PASSED
- test_safety_engine.py::test_safety_on_benign_distress       PASSED
- test_visualizations.py::test_donut_chart_generation         PASSED
- test_visualizations.py::test_comparison_bar_chart           PASSED
- test_visualizations.py::test_intensity_gauge                PASSED
- test_visualizations.py::test_radar_chart                    PASSED
- test_visualizations.py::test_timeline_empty_handling        PASSED
- test_visualizations.py::test_timeline_populated             PASSED
```

---

## 15. Limitations & Future Roadmap

### Current Limitations
- **Linguistic Scope:** Optimized primarily for English text; multilingual expressions are mapped to closest phonetic/lexical equivalents.
- **Sarcasm & Deep Irony:** Highly figurative satire where positive words invert meaning without punctuation clues remains a challenging frontier in NLP.
- **Non-Text Modalities:** The current iteration focuses strictly on written natural language, excluding raw audio acoustics and facial video frames.

### Future Roadmap
- **Multimodal Integration:** Incorporation of acoustic pitch and facial micro-expression features.
- **Cross-Lingual Transfer:** Zero-shot fine-tuning on Indic languages (Hindi, Tamil, Telugu, Kannada) via XLM-RoBERTa.
- **Mobile SDK:** Lightweight ONNX runtime packaging for edge devices and mobile health monitoring.

---

## 16. Responsible AI & Ethics Statement

ANTARA is developed strictly for academic, research, and self-reflection purposes. **It does not provide clinical diagnoses, psychiatric assessments, or medical treatments.** In all instances involving acute self-harm, emotional crisis, or personal danger, users are directed to certified clinical emergency authorities and national 24/7 crisis hotlines.
