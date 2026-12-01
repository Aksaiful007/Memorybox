
"""
MemoryBox - Main Application

Initializes the backend and launches either
the graphical or command-line interface.
"""

import sys

from config import (
    APP_NAME,
    APP_VERSION,
    DATA_DIR,
    MEMORY_FILE
)

from storage.json_storage import (
    JSONStorage,
    StorageError
)

from core.memory_manager import MemoryManager
from core.command_processor import CommandProcessor

from services.search_service import SearchService
from services.timeline_service import TimelineService
from services.summary_service import SummaryService

from interface.cli import CLI
from interface.gui import MemoryBoxGUI


def main():

    print(
        f"Initializing {APP_NAME} v{APP_VERSION}..."
    )

    try:

        # Create data directory

        DATA_DIR.mkdir(
            parents=True,
            exist_ok=True
        )

        # Initialize storage

        storage = JSONStorage(
            MEMORY_FILE
        )

        # Initialize memory manager

        manager = MemoryManager(
            storage
        )

        # Initialize services

        search_service = SearchService(
            manager
        )

        timeline_service = TimelineService(
            manager
        )

        summary_service = SummaryService(
            manager
        )

        # Initialize command processor

        processor = CommandProcessor(

            manager=manager,

            search_service=search_service,

            timeline_service=timeline_service,

            summary_service=summary_service

        )

        # Choose application interface

        if "--cli" in sys.argv:

            application = CLI(
                processor
            )

            application.run()

        else:

            application = MemoryBoxGUI(

                manager=manager,

                search_service=search_service,

                timeline_service=timeline_service,

                summary_service=summary_service

            )

            application.run()

    except StorageError as error:

        print(
            f"Storage initialization failed: {error}"
        )

    except OSError as error:

        print(
            f"Application could not access a required file: {error}"
        )


if __name__ == "__main__":

    main()
