import unittest

from models.memory import Memory

from models.enums import (
    Category,
    Mood,
    MemoryState,
    MemoryAction
)


from core.state_engine import (
    StateEngine,
    StateTransitionError
)


class StateEngineTests(unittest.TestCase):


    def setUp(self):

        self.memory = Memory(

            "M001",

            "Test",

            "Testing state transitions",

            "2026-01-01",

            Category.PERSONAL,

            Mood.CALM,

            MemoryState.NEW

        )


        self.engine = StateEngine()


    def test_new_to_active(self):

        self.engine.transition(

            self.memory,

            MemoryAction.ACTIVATE

        )


        self.assertEqual(

            self.memory.status,

            MemoryState.ACTIVE

        )


    def test_active_to_archived(self):

        self.memory.status = MemoryState.ACTIVE


        self.engine.transition(

            self.memory,

            MemoryAction.ARCHIVE

        )


        self.assertEqual(

            self.memory.status,

            MemoryState.ARCHIVED

        )


    def test_archived_to_active(self):

        self.memory.status = MemoryState.ARCHIVED


        self.engine.transition(

            self.memory,

            MemoryAction.RESTORE

        )


        self.assertEqual(

            self.memory.status,

            MemoryState.ACTIVE

        )


    def test_invalid_transition(self):

        with self.assertRaises(StateTransitionError):

            self.engine.transition(

                self.memory,

                MemoryAction.ARCHIVE

            )


if __name__ == "__main__":

    unittest.main()