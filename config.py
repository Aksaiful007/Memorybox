"""
MemoryBox - Application Configuration

Contains global constants and application settings.
"""

from pathlib import Path


# ==========================================
# APPLICATION INFORMATION
# ==========================================

APP_NAME = "MemoryBox"
APP_VERSION = "1.0.0"

APP_DESCRIPTION = (
    "A Command-Driven Digital Memory Organizer"
)


# ==========================================
# PROJECT DIRECTORIES
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"

MEMORY_FILE = DATA_DIR / "memories.json"


# ==========================================
# MEMORY CONFIGURATION
# ==========================================

MAX_MEMORIES = 200

MAX_TITLE_LENGTH = 100

MAX_DESCRIPTION_LENGTH = 500

MEMORY_ID_PREFIX = "M"

MEMORY_ID_DIGITS = 3


# ==========================================
# DATE CONFIGURATION
# ==========================================

DATE_FORMAT = "%Y-%m-%d"


# ==========================================
# DISPLAY CONFIGURATION
# ==========================================

APP_SEPARATOR = "=" * 60

SECTION_SEPARATOR = "-" * 60