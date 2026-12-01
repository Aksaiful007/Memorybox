import unittest

import tempfile

from pathlib import Path

from storage.json_storage import JSONStorage

from core.memory_manager import MemoryManager


class StorageTests(unittest.TestCase):


    def test_saved_memory_can_be_loaded(self):

        with tempfile.TemporaryDirectory() as folder:

            file_path = Path(folder) / "memories.json"


            storage = JSONStorage(
                file_path
            )


            manager = MemoryManager(
                storage
            )


            manager.create(

                "Storage Test",

                "Checking JSON persistence",

                "2026-01-01",

                "FAMILY",

                "HAPPY"

            )


            loaded_memories = storage.load()


            self.assertEqual(
                len(loaded_memories),
                1
            )


            self.assertEqual(

                loaded_memories[0].title,

                "Storage Test"

            )


if __name__ == "__main__":

    unittest.main()