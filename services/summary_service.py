"""
MemoryBox - Summary and Statistics Service
"""


from collections import Counter

from models.enums import MemoryState


class SummaryService:


    def __init__(self, manager):

        self.manager = manager


    def build(self):

        memories = self.manager.all_memories()


        active = [

            memory

            for memory in memories

            if memory.status == MemoryState.ACTIVE

        ]


        archived = sum(

            memory.status == MemoryState.ARCHIVED

            for memory in memories

        )


        trashed = sum(

            memory.status == MemoryState.TRASHED

            for memory in memories

        )


        important = sum(

            memory.is_important

            for memory in memories

        )


        category_counts = Counter(

            memory.category.value

            for memory in memories

        )


        mood_counts = Counter(

            memory.mood.value

            for memory in memories

        )


        return {

            "total": len(memories),

            "active": len(active),

            "archived": archived,

            "trashed": trashed,

            "important": important,

            "categories": dict(category_counts),

            "moods": dict(mood_counts)

        }