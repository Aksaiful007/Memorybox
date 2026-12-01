"""
MemoryBox - Memory Data Model

Defines the structure of an individual memory.
"""

from dataclasses import dataclass

from models.enums import (
    Category,
    Mood,
    MemoryState
)


@dataclass
class Memory:

    id: str

    title: str

    description: str

    date: str

    category: Category

    mood: Mood

    status: MemoryState = MemoryState.NEW

    is_important: bool = False


    def __str__(self) -> str:

        importance = (
            "IMPORTANT"
            if self.is_important
            else "NORMAL"
        )

        return (
            f"{self.id} | "
            f"{self.title} | "
            f"{self.date} | "
            f"{self.category.value} | "
            f"{self.mood.value} | "
            f"{self.status.value} | "
            f"{importance}"
        )