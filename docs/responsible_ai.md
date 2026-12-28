# Responsible AI Principles & Clinical Ethics Statement

## 1. Non-Diagnostic Boundary (Medical Disclaimer)

ANTARA is an academic machine learning research platform for affective computing and natural language processing.
- **Affective outputs are NOT psychiatric or clinical medical diagnoses.**
- The platform does not diagnose clinical depression, generalized anxiety disorder, bipolar disorder, or any psychiatric pathology.
- Predictions represent probabilistic linguistic patterns detected in written text.

## 2. Decoupled Crisis Safeguarding

In standard generative LLMs or simple emotion classifiers, critical statements such as *"I want to kill myself"* are frequently categorized merely as *"Sadness"* or responded to with open-ended conversation.
ANTARA explicitly decouples safety screening:
- High-priority crisis signals immediately activate an alert banner with verified 24/7 crisis hotlines.
- The system urges immediate human contact with emergency professionals and does not claim to replace therapeutic care.

## 3. Privacy & Data Minimization

- User text inputs are processed strictly locally.
- No third-party tracking, external API transmissions, or cloud telemetry.
- SQLite database stores only session records and provides a one-click session purge mechanism (`Reset Session History`).
- No personally identifiable information (PII) is gathered or sold.
