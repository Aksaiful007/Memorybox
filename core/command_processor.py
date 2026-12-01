"""
MemoryBox - Command Processor

Connects the compiler with the application logic.
"""


from compiler.lexer import Lexer, LexerError

from compiler.parser import Parser, ParserError

from compiler.semantic import (
    SemanticAnalyzer,
    SemanticError
)


from storage.json_storage import StorageError


from models.enums import MemoryAction


from interface.display import (
    memory_table,
    memory_details
)


HELP_TEXT = """

MEMORYBOX COMMAND GUIDE
=======================

CREATE MEMORY
-------------

SAVE "title" "description" YYYY-MM-DD CATEGORY MOOD


DISPLAY MEMORIES
----------------

LIST
LIST ACTIVE
LIST ARCHIVED
LIST TRASHED
LIST ALL


VIEW MEMORY
-----------

VIEW M001


SEARCH
------

SEARCH "university"


FILTER
------

FILTER CATEGORY EDUCATION

FILTER MOOD HAPPY

FILTER DATE 2026-09-01

FILTER STATUS ACTIVE

FILTER IMPORTANT YES


MEMORY MANAGEMENT
-----------------

EDIT M001 TITLE "New Title"

EDIT M001 DESCRIPTION "Updated description"

EDIT M001 DATE 2026-12-01

EDIT M001 CATEGORY EDUCATION

EDIT M001 MOOD HAPPY

IMPORTANT M001

UNMARK M001

ARCHIVE M001

RESTORE M001

TRASH M001

DELETE M001


REPORTS
-------

TIMELINE

SUMMARY


GENERAL
-------

HELP

QUIT


AVAILABLE CATEGORIES
--------------------

EDUCATION
FRIENDS
FAMILY
TRAVEL
ACHIEVEMENT
PERSONAL


AVAILABLE MOODS
---------------

HAPPY
SAD
EXCITED
CALM
NEUTRAL

"""


class CommandProcessor:


    def __init__(
        self,
        manager,
        search_service,
        timeline_service,
        summary_service
    ):

        self.manager = manager

        self.search_service = search_service

        self.timeline_service = timeline_service

        self.summary_service = summary_service


        self.lexer = Lexer()

        self.parser = Parser()

        self.semantic = SemanticAnalyzer()


    def execute(self, source):

        try:

            tokens = self.lexer.tokenize(source)


            command = self.parser.parse(tokens)


            self.semantic.validate(command)


            return self._dispatch(command)


        except (

            LexerError,

            ParserError,

            SemanticError,

            ValueError,

            StorageError

        ) as error:

            return f"Error: {error}"


    def _dispatch(self, command):

        name = command.name

        args = command.arguments


        # SAVE

        if name == "SAVE":

            memory = self.manager.create(

                args[0],

                args[1],

                args[2],

                args[3].upper(),

                args[4].upper()

            )


            return (

                "Memory saved successfully!\n"

                f"Assigned ID: {memory.id}"

            )
                # EDIT

        if name == "EDIT":

            memory = self.manager.update(

                args[0],

                args[1].upper(),

                args[2]

            )


            return (

                f"Memory {memory.id} updated successfully!\n"

                f"Updated field: {args[1].upper()}"

            )

        # LIST

        if name == "LIST":

            status = (

                args[0].upper()

                if args

                else "ACTIVE"

            )


            memories = self.manager.list_memories(status)


            return memory_table(memories)


        # VIEW

        if name == "VIEW":

            memory = self.manager.get(args[0])


            return memory_details(memory)


        # SEARCH

        if name == "SEARCH":

            phrase = " ".join(args)


            results = self.search_service.search(phrase)


            return memory_table(results)


        # FILTER

        if name == "FILTER":

            results = self.search_service.filter(

            args[0].upper(),

            args[1].upper()
)


            return memory_table(results)


        # IMPORTANT

        if name == "IMPORTANT":

            memory = self.manager.set_important(

                args[0],

                True

            )


            return f"{memory.id} marked as important."


        # UNMARK

        if name == "UNMARK":

            memory = self.manager.set_important(

                args[0],

                False

            )


            return f"{memory.id} is no longer important."


        # STATE TRANSITIONS

        state_actions = {

            "ARCHIVE": MemoryAction.ARCHIVE,

            "RESTORE": MemoryAction.RESTORE,

            "TRASH": MemoryAction.TRASH

        }


        if name in state_actions:

            memory = self.manager.change_state(

                args[0],

                state_actions[name]

            )


            return (

                f"{memory.id} state changed to "

                f"{memory.status.value}."

            )


        # PERMANENT DELETE

        if name == "DELETE":

            memory = self.manager.delete_permanently(

                args[0]

            )


            return (

                f"{memory.id} was permanently deleted."

            )


        # TIMELINE

        if name == "TIMELINE":

            memories = self.timeline_service.build()


            return memory_table(memories)


        # SUMMARY

        if name == "SUMMARY":

            summary = self.summary_service.build()


            lines = [

                "MEMORYBOX SUMMARY",

                "==================",

                f"Total memories : {summary['total']}",

                f"Active         : {summary['active']}",

                f"Archived       : {summary['archived']}",

                f"Trashed        : {summary['trashed']}",

                f"Important      : {summary['important']}",

                "",

                "BY CATEGORY"

            ]


            for category, count in sorted(
                summary["categories"].items()
            ):

                lines.append(
                    f"{category}: {count}"
                )


            lines.append("")

            lines.append("BY MOOD")


            for mood, count in sorted(
                summary["moods"].items()
            ):

                lines.append(
                    f"{mood}: {count}"
                )


            return "\n".join(lines)


        # HELP

        if name == "HELP":

            return HELP_TEXT.strip()


        # QUIT

        if name == "QUIT":

            return "__QUIT__"


        return "Unknown operation."