# ANTARA System Architecture Specification

## 1. Architectural Overview

ANTARA (**Affective Natural-language Technology for Analysis, Response & Assistance**) is engineered as a decoupled, multi-tier affective intelligence and crisis detection platform.

```mermaid
flowchart TD
    User([User Natural Language Input]) --> Preprocess[Text Preprocessing & Contraction Expansion]
    Preprocess --> Validate{Input Validation}
    
    Validate -- Invalid --> ErrorUI[Descriptive Validation Card]
    Validate -- Valid --> DualCore[Dual-Engine Processing]
    
    subgraph Engine1 [Affective Intelligence Engine]
        DualCore --> TFIDF[Sublinear N-Gram Vectorizer 1-3 grams]
        TFIDF --> MultiClf[Balanced Multinomial Classifier]
        MultiClf --> Posteriors[12-Class Calibrated Probabilities]
        Posteriors --> Dominant[Dominant & Secondary Emotion Signals]
        Posteriors --> IntensityCalc[Intensity Spectrum Estimator]
    end
    
    subgraph Engine2 [Independent Safety Safeguard Engine]
        DualCore --> SafetyML[Safety Vectorizer & Classifier]
        DualCore --> Heuristic[Clinical Intent Pattern Safeguard]
        SafetyML & Heuristic --> SafetyTier[Safety Tier Classification]
        SafetyTier --> HotlineDir[Crisis Hotline Directory]
    end
    
    subgraph ContextSupport [Thematic & Support Grounding]
        DualCore --> ContextEngine[Evidence-Based Thematic Analyzer]
        Dominant & ContextEngine --> SupportEngine[Non-Diagnostic Supportive Reflection]
    end
    
    Dominant & Posteriors & IntensityCalc & SafetyTier & ContextEngine & SupportEngine --> Persist[SQLite Session Persistence]
    Persist --> UILayer[Streamlit Interactive Plotly Dashboard]
```

## 2. Component Breakdown

### 2.1 Ingestion & Preprocessing Layer (`training/preprocess.py`, `utils/validators.py`)
- **Length Filtering:** Limits raw input to 1500 characters to prevent memory DOS.
- **Affective Contraction Expansion:** Maps conversational contractions (`can't`, `i'm`, `didn't`) to preserve grammatical polarity.
- **Punctuation Cluster Preservation:** Normalizes repeated exclamations (`!!` -> `[EMPH_EXCL]`) and question clusters (`??` -> `[EMPH_QMARK]`) into distinct affective tokens.
- **Repetition Normalization:** Collapses character elongations (`soooo` -> `soo`) to align with lexical vocabulary.

### 2.2 Emotion Engine (`core/emotion_engine.py`)
- Evaluates across 12 distinct affective dimensions: `joy`, `sadness`, `anger`, `fear`, `love`, `surprise`, `frustration`, `nervousness`, `disappointment`, `gratitude`, `confusion`, and `neutral`.
- Computes genuine calibrated posterior probabilities that sum to 1.0 ($\sum_{i=1}^{12} P(E_i) = 1.0$).
- Quantifies continuous emotional intensity combining model confidence, class margin, and lexical amplifiers.

### 2.3 Independent Safety Engine (`core/safety_engine.py`)
- Decoupled from emotion prediction to prevent misclassifying life-threatening crisis statements as generic negative emotions.
- Tri-tier risk taxonomy:
  1. `No clear safety signal detected` (Standard baseline)
  2. `Concerning signal detected` (Elevated prolonged distress)
  3. `High-priority safety signal detected` (Acute suicidal ideation or self-harm)
- Immediate escalation triggers verified 24/7 crisis hotlines (Tele-MANAS, Vandrevala, KIRAN, AASRA, 988).

### 2.4 Contextual Grounding Layer (`core/contextual_analysis.py`)
- Identifies grounded thematic domains: Academic pressure, Work-related stress, Relationship difficulties, Family concerns, Personal uncertainty, Social isolation, Emotional frustration, Fear or worry, and Positive experiences.
- Restricts contextual interpretations to observed text vocabulary without speculative personal assumptions.

### 2.5 Presentation Layer (`components/charts.py`, `pages/`, `styles/main.css`)
- Streamlit multi-page interface governed by ANTARA's strict brand palette:
  - Vibrant Violet (`#6C3BFF`)
  - Electric Coral (`#FF6B6B`)
  - Bright Teal (`#00BFA6`)
  - Sunshine Amber (`#FFC857`)
  - Warm Ivory (`#FFF8F1`)
  - Midnight Plum (`#24152F`)
  - White (`#FFFFFF`)
  - Soft Lavender (`#F0E8FF`)
- **Strictly zero blue shades across all charts and UI components.**
- Interactive Plotly figures: Radar, Donut, Comparative Bar, Intensity Gauge, and Historical Progression Timeline.
