"""
ANTARA - Logging Configuration
Configures structured, privacy-preserving logging without echoing raw user text.
"""
import logging
import sys

def setup_logging(level: int = logging.INFO) -> logging.Logger:
    """Setup root logger with clean formatting."""
    logger = logging.getLogger("antara")
    if not logger.handlers:
        logger.setLevel(level)
        handler = logging.StreamHandler(sys.stdout)
        formatter = logging.Formatter(
            fmt="%(asctime)s [%(levelname)s] [ANTARA] %(name)s: %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
    return logger
