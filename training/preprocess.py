"""
ANTARA - Text Preprocessing Pipeline
Preserves affective cues, expands contractions, retains emotional negations.
"""
import re
from typing import List

# Common English Contractions
CONTRACTIONS = {
    r"can\'t": "cannot",
    r"won\'t": "will not",
    r"n\'t": " not",
    r"\'re": " are",
    r"\'s": " is",
    r"\'d": " would",
    r"\'ll": " will",
    r"\'t": " not",
    r"\'ve": " have",
    r"\'m": " am",
    r"i\'m": "i am",
    r"it\'s": "it is",
    r"don\'t": "do not",
    r"doesn\'t": "does not",
    r"didn\'t": "did not",
    r"haven\'t": "have not",
    r"hasn\'t": "has not",
    r"hadn\'t": "had not"
}

# Negation words to retain specifically for emotion classification
NEGATION_TOKENS = {"not", "never", "no", "without", "hardly", "barely", "scarcely", "cannot"}

def expand_contractions(text: str) -> str:
    """Expand conversational contractions to preserve affective polarity."""
    lower_text = text.lower()
    for contraction, expansion in CONTRACTIONS.items():
        lower_text = re.sub(contraction, expansion, lower_text)
    return lower_text

def clean_affective_text(text: str) -> str:
    """
    Clean text while preserving emotional signals:
    - Normalizes elongated characters (e.g. 'sooooo' -> 'soo')
    - Preserves emotional punctuation clusters as explicit tokens
    - Strips URLs and excessive HTML artifacts
    - Retains lowercased affective tokens
    """
    if not text:
        return ""

    # Strip URLs and mentions
    text = re.sub(r"https?://\S+|www\.\S+", "", text)
    text = re.sub(r"@\w+", "", text)

    # Expand contractions
    text = expand_contractions(text)

    # Normalize character repetition (e.g., 'sooooo' -> 'soo', 'yaaaay' -> 'yaay')
    text = re.sub(r"(.)\1{2,}", r"\1\1", text)

    # Normalize emotional punctuation clusters to distinct sentiment tokens
    text = re.sub(r"!{2,}", " [EMPH_EXCL] ", text)
    text = re.sub(r"\?{2,}", " [EMPH_QMARK] ", text)
    text = re.sub(r"\?!|\!\?", " [EMPH_CONFUSED] ", text)

    # Clean residual special characters, keeping basic letters, numbers, spaces, and token brackets
    text = re.sub(r"[^a-zA-Z0-9\s\[\]\_]", " ", text)

    # Collapse multiple whitespaces
    text = re.sub(r"\s+", " ", text).strip()

    return text
