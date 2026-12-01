"""
MemoryBox - JSON Storage System
"""


import json

from pathlib import Path

from models.memory import Memory

from models.enums import (
    Category,
    Mood,
    MemoryState
)


class StorageError(RuntimeError):
    pass


class JSONStorage:


    def __init__(self, file_path: Path):

        self.file_path = Path(file_path)


    def load(self):

        if not self.file_path.exists():

            return []


        try:

            raw_data = json.loads(

                self.file_path.read_text(
                    encoding="utf-8"
                )

            )


            if not isinstance(raw_data, list):

                raise StorageError(
                    "Memory data must be stored as a JSON list."
                )


            memories = []


            for item in raw_data:

                memory = Memory(

                    id=item["id"],

                    title=item["title"],

                    description=item["description"],

                    date=item["date"],

                    category=Category[item["category"]],

                    mood=Mood[item["mood"]],

                    status=MemoryState[item["status"]],

                    is_important=bool(
                        item.get("is_important", False)
                    )

                )


                memories.append(memory)


            return memories


        except (json.JSONDecodeError, KeyError, TypeError, ValueError) as error:

            raise StorageError(
                f"Could not load memory data: {error}"
            ) from error


        except OSError as error:

            raise StorageError(
                f"Could not access memory file: {error}"
            ) from error


    def save(self, memories):

        self.file_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )


        data = []


        for memory in memories:

            record = {

                "id": memory.id,

                "title": memory.title,

                "description": memory.description,

                "date": memory.date,

                "category": memory.category.name,

                "mood": memory.mood.name,

                "status": memory.status.name,

                "is_important": memory.is_important

            }


            data.append(record)


        try:

            self.file_path.write_text(

                json.dumps(
                    data,
                    indent=4,
                    ensure_ascii=False
                ),

                encoding="utf-8"

            )


        except OSError as error:

            raise StorageError(
                f"Could not save memory data: {error}"
            ) from error