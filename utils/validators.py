"""
ANTARA - Input Validation Module
Handles boundary conditions, empty checks, length constraints, and malformed inputs.
"""
from dataclasses import dataclass
from typing import Optional
from config.settings import MAX_INPUT_LENGTH

@dataclass
class ValidationResult:
    is_valid: bool
    cleaned_text: str
    error_message: Optional[str] = None
    character_count: int = 0
    word_count: int = 0

def validate_input_text(text: Optional[str]) -> ValidationResult:
    """
    Validate user input text for emotion analysis.
    Returns ValidationResult with cleaned text or descriptive user-facing error.
    """
    if text is None:
        return ValidationResult(
            is_valid=False,
            cleaned_text="",
            error_message="Please enter some text to analyze your emotional state."
        )

    # Strip extraneous outer whitespace
    cleaned = text.strip()

    if not cleaned:
        return ValidationResult(
            is_valid=False,
            cleaned_text="",
            error_message="Input cannot be empty or contain only whitespace. Please express your thoughts in words."
        )

    # Check minimum meaningful length (at least 2 alphabetical characters)
    alpha_chars = [c for c in cleaned if c.isalpha()]
    if len(alpha_chars) < 2:
        return ValidationResult(
            is_valid=False,
            cleaned_text=cleaned,
            error_message="Please provide meaningful words or sentences so ANTARA can detect emotional patterns."
        )

    # Check excessive length
    if len(cleaned) > MAX_INPUT_LENGTH:
        return ValidationResult(
            is_valid=False,
            cleaned_text=cleaned[:MAX_INPUT_LENGTH],
            error_message=f"Input exceeds maximum allowed length of {MAX_INPUT_LENGTH} characters. Please shorten your message."
        )

    words = cleaned.split()
    return ValidationResult(
        is_valid=True,
        cleaned_text=cleaned,
        error_message=None,
        character_count=len(cleaned),
        word_count=len(words)
    )
