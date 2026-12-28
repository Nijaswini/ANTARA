"""
ANTARA - Constants and Design System Definitions
Affective Natural-language Technology for Analysis, Response & Assistance
Centralized Color Configuration & System Specifications
"""

# Brand Identity
PRODUCT_NAME = "ANTARA"
PRODUCT_FULL_NAME = "Affective Natural-language Technology for Analysis, Response & Assistance"
TAGLINE = "Understanding What Lies Within."
VERSION = "2.0.0"

# Core Brand Color Palette
COLORS = {
    # Brand Primary & Accents
    "primary": "#C65D3B",            # Warm Terracotta: Primary brand, main CTA buttons, active nav
    "primary_hover": "#A84A2E",      # Darker Terracotta: Hover state for primary buttons
    "primary_active": "#8E3B22",     # Deep Terracotta: Active/pressed state
    "accent_sage": "#7A9A7E",        # Sage Green: Positive indicators, secondary accents
    "accent_peach": "#FDE8D8",       # Soft Peach: Secondary backgrounds, pill accents
    "emotional_highlight": "#C65D3B",# Terracotta: Emotion highlights, expressive accents
    "positive_analytics": "#7A9A7E", # Sage Green: Positive indicators, secondary accents
    "accent_amber": "#E29547",       # Warm Amber: Important highlights, attention indicators
    
    # Backgrounds & Neutral Surfaces
    "bg_warm": "#FFF8F0",            # Warm Cream: Main application background
    "text_dark": "#2B1D16",          # Dark Warm Brown: Headings, primary text
    "surface": "#FFFFFF",            # Pure White: Cards, input fields, clean surfaces
    "bg_lavender": "#FDE8D8",        # Soft Peach: Secondary cards, highlighted sections
    "text_muted": "#756358",         # Muted Warm Brown: Secondary text
    "border_subtle": "#EAD7C7",      # Soft warm border: Clean card and input borders
    "card_shadow": "rgba(43, 29, 22, 0.06)", # Subtle warm shadow

    # Pale Contextual Tints
    "pale_coral": "#FDF0EA",         # Pale Terracotta: Emotion-related backgrounds & high-priority safety
    "pale_teal": "#F0F5F1",          # Pale Sage: Positive analytics backgrounds & baseline safety
    "pale_amber": "#FCF4EB",         # Pale Amber: Attention-related backgrounds & concerning safety
    
    # Gradients
    "gradient_primary": "linear-gradient(135deg, #C65D3B 0%, #E2805A 100%)",  # Warm Terracotta gradient
    "gradient_secondary": "linear-gradient(135deg, #7A9A7E 0%, #A3BEA6 100%)", # Sage gradient
    "gradient_hero": "radial-gradient(ellipse at 50% -20%, #FDE8D8 0%, #FFF8F0 75%)"
}

# Emotion Visualization Colour Mapping (Warm Earthy Palette - NO BLUE)
EMOTION_COLORS = {
    "joy": "#E29547",             # Warm Amber
    "happiness": "#7A9A7E",       # Sage Green
    "sadness": "#B07D62",         # Dusty Terracotta
    "anger": "#C65D3B",           # Terracotta Rust
    "fear": "#936353",            # Deep Earth
    "nervousness": "#E0876A",     # Warm Coral
    "love": "#D47363",            # Dusty Rose Coral
    "gratitude": "#7A9A7E",       # Sage Green
    "surprise": "#E8A858",        # Ochre Gold
    "frustration": "#B85438",     # Burnt Terracotta
    "disappointment": "#8D6E63",  # Muted Clay
    "confusion": "#C49A77",       # Warm Sand
    "neutral": "#9E8E85"          # Warm Taupe
}

# Supported Emotion Taxonomy (12 Classes + Neutral)
EMOTION_TAXONOMY = [
    "joy",
    "sadness",
    "anger",
    "fear",
    "love",
    "surprise",
    "frustration",
    "nervousness",
    "disappointment",
    "gratitude",
    "confusion",
    "neutral"
]

# Safety Color System (Section 4 of Specification)
SAFETY_COLORS = {
    "NO_SIGNAL": {
        "color": "#7A9A7E",       # Sage Green
        "bg": "#F0F5F1",          # Pale Sage
        "label": "No clear safety signal detected",
        "icon": "🛡️"
    },
    "CONCERNING": {
        "color": "#E29547",       # Warm Amber
        "bg": "#FCF4EB",          # Pale Amber
        "label": "Concerning signal detected",
        "icon": "⚠️"
    },
    "HIGH_PRIORITY": {
        "color": "#C65D3B",       # Warm Terracotta
        "bg": "#FDF0EA",          # Pale Terracotta
        "label": "High-priority safety signal detected",
        "icon": "🚨"
    }
}

SAFETY_LEVELS = {
    "NO_SIGNAL": "No clear safety signal detected",
    "CONCERNING": "Concerning signal detected",
    "HIGH_PRIORITY": "High-priority safety signal detected"
}

# Contextual Themes
CONTEXT_THEMES = [
    "Academic pressure",
    "Work-related stress",
    "Relationship difficulties",
    "Family-related concerns",
    "Personal uncertainty",
    "Social isolation",
    "Emotional frustration",
    "Fear or worry",
    "Positive experiences",
    "General emotional expression"
]

# Crisis Support Resources Directory
SUPPORT_RESOURCES = [
    {
        "name": "Tele-MANAS (Govt. of India)",
        "number": "14416 / 1800 891 4416",
        "description": "24/7 Free Comprehensive Mental Health Tele-Care Service available in 20+ languages across India.",
        "type": "Toll-Free Crisis Support",
        "availability": "24/7, 365 days"
    },
    {
        "name": "Vandrevala Foundation Helpline",
        "number": "+91 9999 666 555",
        "description": "Free, confidential 24/7 crisis counselling and emotional support provided by trained clinical psychologists.",
        "type": "Confidential Counseling",
        "availability": "24/7, 365 days"
    },
    {
        "name": "KIRAN Helpline (Dept. of Empowerment of Persons with Disabilities)",
        "number": "1800-599-0019",
        "description": "National helpline offering mental health rehabilitation and early intervention.",
        "type": "Government Helpline",
        "availability": "24/7"
    },
    {
        "name": "AASRA Suicide Prevention",
        "number": "+91-9820466726",
        "description": "Professional voluntary crisis intervention helpline for people feeling depressed or suicidal.",
        "type": "Crisis Intervention",
        "availability": "24/7"
    },
    {
        "name": "International Crisis Network (988)",
        "number": "988 (USA/Canada) | 111 (UK) | 112 (EU/Global)",
        "description": "Global emergency and crisis support network. Dial local emergency services for imminent danger.",
        "type": "Emergency Services",
        "availability": "24/7 Immediate"
    }
]
