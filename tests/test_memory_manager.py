import unittest

import tempfile

from pathlib import Path

from storage.json_storage import JSONStorage

from core.memory_manager import MemoryManager

from models.enums import (
    Category,
    MemoryAction,
    MemoryState
)


class MemoryManagerTests(unittest.TestCase):


    def setUp(self):

        self.temp_dir = tempfile.TemporaryDirectory()


        storage = JSONStorage(

            Path(self.temp_dir.name) / "memories.json"

        )


        self.manager = MemoryManager(
            storage
        )


    def tearDown(self):

        self.temp_dir.cleanup()


    def test_create_memory(self):

        memory = self.manager.create(

            "Test Memory",

            "Testing memory creation",

            "2026-01-01",

            "EDUCATION",

            "HAPPY"

        )


        self.assertEqual(
            memory.id,
            "M001"
        )


        self.assertEqual(
            memory.status,
            MemoryState.ACTIVE
        )


    def test_archive_memory(self):

        memory = self.manager.create(

            "Test Memory",

            "Testing archive",

            "2026-01-01",

            "EDUCATION",

            "HAPPY"

        )


        self.manager.change_state(

            memory.id,

            MemoryAction.ARCHIVE

        )


        self.assertEqual(

            memory.status,

            MemoryState.ARCHIVED

        )


    def test_restore_memory(self):

        memory = self.manager.create(

            "Test Memory",

            "Testing restore",

            "2026-01-01",

            "EDUCATION",

            "HAPPY"

        )


        self.manager.change_state(

            memory.id,

            MemoryAction.ARCHIVE

        )


        self.manager.change_state(

            memory.id,

            MemoryAction.RESTORE

        )


        self.assertEqual(

            memory.status,

            MemoryState.ACTIVE

        )


if __name__ == "__main__":

    unittest.main()
def test_update_title(self):

    memory = self.manager.create(
        "Old Title",
        "Test description",
        "2026-11-30",
        "EDUCATION",
        "HAPPY"
    )

    updated = self.manager.update(
        memory.id,
        "TITLE",
        "New Title"
    )

    self.assertEqual(updated.title, "New Title")


def test_update_category(self):

    memory = self.manager.create(
        "Test",
        "Description",
        "2026-11-30",
        "EDUCATION",
        "HAPPY"
    )

    updated = self.manager.update(
        memory.id,
        "CATEGORY",
        "TRAVEL"
    )

    self.assertEqual(updated.category, Category.TRAVEL)


def test_update_trashed_memory(self):

    memory = self.manager.create(
        "Test",
        "Description",
        "2026-11-30",
        "EDUCATION",
        "HAPPY"
    )

    self.manager.change_state(
        memory.id,
        MemoryAction.TRASH
    )

    with self.assertRaises(ValueError):

        self.manager.update(
            memory.id,
            "TITLE",
            "New Title"
        )