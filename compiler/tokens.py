"""
MemoryBox - Token Definitions
"""

from dataclasses import dataclass
from enum import Enum


class TokenType(Enum):

    WORD = "WORD"

    STRING = "STRING"


@dataclass(frozen=True)
class Token:

    type: TokenType

    value: str

    position: int