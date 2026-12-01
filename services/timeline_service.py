"""
MemoryBox - Timeline Service
"""


from models.enums import MemoryState


class TimelineService:


    def __init__(self, manager):

        self.manager = manager


    def build(self):

        memories = [

            memory

            for memory in self.manager.all_memories()

            if memory.status != MemoryState.TRASHED

        ]


        return sorted(

            memories,

            key=lambda memory: (
                memory.date,
                memory.id
            )

        )