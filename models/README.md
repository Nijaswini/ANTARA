# ANTARA Serialized Models Directory

This directory stores trained model pipelines and test-set evaluation results.

## Model Artifacts
- `antara_emotion_model.joblib`: Serialized 12-class sublinear TF-IDF + balanced multinomial classification pipeline.
- `antara_safety_model.joblib`: Serialized safety and crisis classification pipeline.
- `evaluation_metrics.json`: Test-set evaluation results containing overall accuracy, macro F1, weighted F1, per-class classification report, and confusion matrix.
