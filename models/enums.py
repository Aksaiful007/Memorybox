"""
MemoryBox - Enumerations

Defines lifecycle states, categories, moods,
and state-changing actions.
"""

from enum import Enum


# ==========================================
# MEMORY LIFECYCLE STATES
# ==========================================

class MemoryState(Enum):

    NEW = "NEW"

    ACTIVE = "ACTIVE"

    ARCHIVED = "ARCHIVED"

    TRASHED = "TRASHED"


# ==========================================
# MEMORY CATEGORIES
# ==========================================

class Category(Enum):

    EDUCATION = "EDUCATION"

    FRIENDS = "FRIENDS"

    FAMILY = "FAMILY"

    TRAVEL = "TRAVEL"

    ACHIEVEMENT = "ACHIEVEMENT"

    PERSONAL = "PERSONAL"


# ==========================================
# MEMORY MOODS
# ==========================================

class Mood(Enum):

    HAPPY = "HAPPY"

    SAD = "SAD"

    EXCITED = "EXCITED"

    CALM = "CALM"

    NEUTRAL = "NEUTRAL"


# ==========================================
# MEMORY STATE ACTIONS
# ==========================================

class MemoryAction(Enum):

    ACTIVATE = "ACTIVATE"

    ARCHIVE = "ARCHIVE"

    RESTORE = "RESTORE"

    TRASH = "TRASH"