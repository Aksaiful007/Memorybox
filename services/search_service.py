"""
MemoryBox - Search and Filtering Service
"""


from models.enums import (
    Category,
    Mood,
    MemoryState
)


class SearchService:


    def __init__(self, manager):

        self.manager = manager


    def search(self, phrase):

        phrase = phrase.casefold()


        results = []


        for memory in self.manager.all_memories():

            if memory.status == MemoryState.TRASHED:

                continue


            searchable_text = (
                memory.title + " " + memory.description
            ).casefold()


            if phrase in searchable_text:

                results.append(memory)


        return results


    def filter(self, field, value):

        field = field.upper()

        value = value.upper()


        memories = [

            memory

            for memory in self.manager.all_memories()

            if memory.status != MemoryState.TRASHED

        ]


        if field == "CATEGORY":

            return [

                memory

                for memory in memories

                if memory.category == Category[value]

            ]


        if field == "MOOD":

            return [

                memory

                for memory in memories

                if memory.mood == Mood[value]

            ]


        if field == "DATE":

            return [

                memory

                for memory in memories

                if memory.date == value

            ]


        if field == "STATUS":

            return [

                memory

                for memory in memories

                if memory.status == MemoryState[value]

            ]


        if field == "IMPORTANT":

            expected = value in {"YES", "TRUE"}


            return [

                memory

                for memory in memories

                if memory.is_important == expected

            ]


        return []