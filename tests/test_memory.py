import unittest

from models.memory import Memory

from models.enums import (
    Category,
    Mood,
    MemoryState
)


class MemoryModelTests(unittest.TestCase):


    def test_memory_default_values(self):

        memory = Memory(

            "M001",

            "Test Memory",

            "Testing the model",

            "2026-01-01",

            Category.EDUCATION,

            Mood.HAPPY

        )


        self.assertEqual(
            memory.status,
            MemoryState.NEW
        )


        self.assertFalse(
            memory.is_important
        )


    def test_memory_string_representation(self):

        memory = Memory(

            "M001",

            "Test Memory",

            "Testing",

            "2026-01-01",

            Category.EDUCATION,

            Mood.HAPPY

        )


        self.assertIn(
            "M001",
            str(memory)
        )


if __name__ == "__main__":

    unittest.main()