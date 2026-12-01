"""
MemoryBox - Memory Manager
"""


from config import (
    MAX_MEMORIES,
    MEMORY_ID_PREFIX,
    MEMORY_ID_DIGITS,
    MAX_TITLE_LENGTH,
    MAX_DESCRIPTION_LENGTH,
    DATE_FORMAT
)
from datetime import datetime

from config import DATE_FORMAT

from models.memory import Memory

from models.enums import (
    Category,
    Mood,
    MemoryState,
    MemoryAction
)


from core.state_engine import StateEngine


class MemoryManager:


    def __init__(self, storage):

        self.storage = storage

        self.state_engine = StateEngine()

        self.memories = self.storage.load()


    def _save(self):

        self.storage.save(self.memories)


    def _find(self, memory_id):

        for memory in self.memories:

            if memory.id == memory_id.upper():

                return memory


        raise ValueError(
            f"Memory {memory_id.upper()} was not found."
        )


    def _next_id(self):

        highest = 0


        for memory in self.memories:

            try:

                number = int(memory.id[1:])

                highest = max(highest, number)

            except (ValueError, IndexError):

                continue


        next_number = highest + 1


        return (
            f"{MEMORY_ID_PREFIX}"
            f"{next_number:0{MEMORY_ID_DIGITS}d}"
        )


    def create(
        self,
        title,
        description,
        date,
        category,
        mood
    ):

        if len(self.memories) >= MAX_MEMORIES:

            raise ValueError(
                f"Maximum memory limit of {MAX_MEMORIES} reached."
            )


        memory = Memory(

            id=self._next_id(),

            title=title,

            description=description,

            date=date,

            category=Category[category.upper()],

            mood=Mood[mood.upper()]

        )


        self.state_engine.transition(
            memory,
            MemoryAction.ACTIVATE
        )


        self.memories.append(memory)


        self._save()


        return memory


    def get(self, memory_id):

        return self._find(memory_id)


    def list_memories(self, status="ACTIVE"):

        if status.upper() == "ALL":

            return list(self.memories)


        return [

            memory

            for memory in self.memories

            if memory.status.value == status.upper()

        ]


    def change_state(self, memory_id, action):

        memory = self._find(memory_id)


        self.state_engine.transition(
            memory,
            action
        )


        self._save()


        return memory


    def set_important(self, memory_id, value=True):

        memory = self._find(memory_id)


        if memory.status == MemoryState.TRASHED:

            raise ValueError(
                "A trashed memory cannot be marked important."
            )


        memory.is_important = value


        self._save()


        return memory


    def delete_permanently(self, memory_id):

        memory = self._find(memory_id)


        if memory.status != MemoryState.TRASHED:

            raise ValueError(
                "Move the memory to TRASH before deleting it permanently."
            )


        self.memories.remove(memory)


        self._save()


        return memory


    def update(self, memory_id, field, value):

        memory = self._find(memory_id)

        if memory.status == MemoryState.TRASHED:
            raise ValueError(
                "A trashed memory cannot be edited. Restore it first."
            )

        field = field.upper()

        editable_fields = {
            "TITLE",
            "DESCRIPTION",
            "DATE",
            "CATEGORY",
            "MOOD"
        }

        if field not in editable_fields:
            raise ValueError("Invalid editable field.")

        # Validate and prepare the new value.

        if field == "TITLE":

            if not value.strip():
                raise ValueError("Title cannot be empty.")

            if len(value) > MAX_TITLE_LENGTH:
                raise ValueError(f"Title cannot exceed {MAX_TITLE_LENGTH} characters.")

            memory.title = value

        elif field == "DESCRIPTION":

            if not value.strip():
                raise ValueError("Description cannot be empty.")

            if len(value) > MAX_DESCRIPTION_LENGTH:
                raise ValueError(f"Description cannot exceed {MAX_DESCRIPTION_LENGTH} characters.")

            memory.description = value

        elif field == "DATE":

            try:
                datetime.strptime(value, DATE_FORMAT)

            except ValueError:
                raise ValueError(
                    "Date must be valid and use YYYY-MM-DD."
                )

            memory.date = value

        elif field == "CATEGORY":

            try:
                memory.category = Category[value.upper()]

            except KeyError:
                raise ValueError("Invalid memory category.")

        elif field == "MOOD":

            try:
                memory.mood = Mood[value.upper()]

            except KeyError:
                raise ValueError("Invalid memory mood.")

        self._save()

        return memory


    def all_memories(self):

        return list(self.memories)