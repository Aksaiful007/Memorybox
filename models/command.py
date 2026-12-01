"""
MemoryBox - Command Data Model

Represents a structured command
after parsing.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class ParsedCommand:

    name: str

    arguments: tuple[str, ...] = ()