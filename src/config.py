import os
from pathlib import Path

# Project Root
ROOT_DIR = Path(__file__).parent.parent

# Streamlit Configuration
PAGE_TITLE = "Auditor CLARA | Ibermutua"
PAGE_ICON = "📝"
LAYOUT = "wide"
INITIAL_SIDEBAR_STATE = "expanded"

# Model Configuration
DEFAULT_MODEL = "claude-sonnet-4-20250514"
ANTHROPIC_API_KEY_ENV = "ANTHROPIC_API_KEY"

# File Upload Configuration
ALLOWED_EXTENSIONS = ["pdf", "docx"]
MAX_FILE_SIZE_MB = 10

# UI Configuration
THEME_COLOR = "#2563eb"  # Blue-600
