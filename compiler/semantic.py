"""
MemoryBox - Semantic Analyzer

Validates command meaning and argument values.
"""


import re

from datetime import datetime

from config import (
    MAX_TITLE_LENGTH,
    MAX_DESCRIPTION_LENGTH,
    DATE_FORMAT
)

from models.enums import (
    Category,
    Mood,
    MemoryState
)


class SemanticError(ValueError):
    pass


class SemanticAnalyzer:

    COMMANDS = {

        "SAVE",
        "EDIT",
        "LIST",
        "VIEW",
        "SEARCH",
        "FILTER",
        "IMPORTANT",
        "UNMARK",
        "ARCHIVE",
        "RESTORE",
        "TRASH",
        "DELETE",
        "TIMELINE",
        "SUMMARY",
        "HELP",
        "QUIT"

    }


    ID_PATTERN = re.compile(r"^M\d{3}$")


    def validate(self, command):

        name = command.name

        args = command.arguments


        # Validate command name

        if name not in self.COMMANDS:

            raise SemanticError(
                f"Unknown command: {name}. Type HELP for commands."
            )


        # Validate exact argument counts

        exact_counts = {

            "SAVE": 5,
            "EDIT": 3,

            "VIEW": 1,

            "IMPORTANT": 1,

            "UNMARK": 1,

            "ARCHIVE": 1,

            "RESTORE": 1,

            "TRASH": 1,

            "DELETE": 1,

            "FILTER": 2,

            "TIMELINE": 0,

            "SUMMARY": 0,

            "HELP": 0,

            "QUIT": 0

        }


        if name in exact_counts:

            expected = exact_counts[name]

            actual = len(args)

            if actual != expected:

                raise SemanticError(
                    f"{name} expects {expected} argument(s), "
                    f"but received {actual}."
                )


        # LIST validation

        if name == "LIST":

            if len(args) > 1:

                raise SemanticError(
                    "LIST accepts at most one filter."
                )


            if args and args[0].upper() not in {

                "ACTIVE",
                "ARCHIVED",
                "TRASHED",
                "ALL"

            }:

                raise SemanticError(
                    "Use ACTIVE, ARCHIVED, TRASHED, or ALL."
                )


        # SEARCH validation

        if name == "SEARCH":

            if not args:

                raise SemanticError(
                    "SEARCH requires a search term."
                )


        # SAVE validation

        if name == "SAVE":

            title = args[0]

            description = args[1]

            date_text = args[2]

            category = args[3].upper()

            mood = args[4].upper()


            if not title.strip():

                raise SemanticError(
                    "Title cannot be empty."
                )


            if not description.strip():

                raise SemanticError(
                    "Description cannot be empty."
                )


            if len(title) > MAX_TITLE_LENGTH:

                raise SemanticError(
                    f"Title cannot exceed {MAX_TITLE_LENGTH} characters."
                )


            if len(description) > MAX_DESCRIPTION_LENGTH:

                raise SemanticError(
                    f"Description cannot exceed "
                    f"{MAX_DESCRIPTION_LENGTH} characters."
                )


            try:

                datetime.strptime(
                    date_text,
                    DATE_FORMAT
                )

            except ValueError:

                raise SemanticError(
                    "Date must be valid and use YYYY-MM-DD."
                )


            if category not in Category.__members__:

                raise SemanticError(
                    "Invalid category. Available: "
                    + ", ".join(Category.__members__)
                )


            if mood not in Mood.__members__:

                raise SemanticError(
                    "Invalid mood. Available: "
                    + ", ".join(Mood.__members__)
                )
                # EDIT validation

        if name == "EDIT":

            memory_id = args[0].upper()

            field = args[1].upper()

            value = args[2]


            if not self.ID_PATTERN.fullmatch(memory_id):

                raise SemanticError(
                    "Invalid memory ID. Expected format: M001."
                )


            allowed_fields = {

                "TITLE",
                "DESCRIPTION",
                "DATE",
                "CATEGORY",
                "MOOD"

            }


            if field not in allowed_fields:

                raise SemanticError(
                    "Invalid EDIT field. Use TITLE, DESCRIPTION, "
                    "DATE, CATEGORY, or MOOD."
                )


            if field == "TITLE":

                if not value.strip():

                    raise SemanticError(
                        "Title cannot be empty."
                    )

                if len(value) > MAX_TITLE_LENGTH:

                    raise SemanticError(
                        f"Title cannot exceed {MAX_TITLE_LENGTH} characters."
                    )


            elif field == "DESCRIPTION":

                if not value.strip():

                    raise SemanticError(
                        "Description cannot be empty."
                    )

                if len(value) > MAX_DESCRIPTION_LENGTH:

                    raise SemanticError(
                        f"Description cannot exceed "
                        f"{MAX_DESCRIPTION_LENGTH} characters."
                    )


            elif field == "DATE":

                try:

                    datetime.strptime(
                        value,
                        DATE_FORMAT
                    )

                except ValueError:

                    raise SemanticError(
                        "Date must be valid and use YYYY-MM-DD."
                    )


            elif field == "CATEGORY":

                if value.upper() not in Category.__members__:

                    raise SemanticError(
                        "Unknown category."
                    )


            elif field == "MOOD":

                if value.upper() not in Mood.__members__:

                    raise SemanticError(
                        "Unknown mood."
                    )

        # FILTER validation

        if name == "FILTER":

            field = args[0].upper()

            value = args[1].upper()


            allowed_fields = {

                "CATEGORY",
                "MOOD",
                "DATE",
                "STATUS",
                "IMPORTANT"

            }


            if field not in allowed_fields:

                raise SemanticError(
                    "Invalid filter field."
                )


            if field == "CATEGORY":

                if value not in Category.__members__:

                    raise SemanticError(
                        "Unknown category."
                    )


            elif field == "MOOD":

                if value not in Mood.__members__:

                    raise SemanticError(
                        "Unknown mood."
                    )


            elif field == "STATUS":

                if value not in MemoryState.__members__:

                    raise SemanticError(
                        "Unknown memory status."
                    )


            elif field == "IMPORTANT":

                if value not in {
                    "YES",
                    "NO",
                    "TRUE",
                    "FALSE"
                }:

                    raise SemanticError(
                        "Use YES or NO for IMPORTANT."
                    )


            elif field == "DATE":

                try:

                    datetime.strptime(
                        args[1],
                        DATE_FORMAT
                    )

                except ValueError:

                    raise SemanticError(
                        "Date must be valid and use YYYY-MM-DD."
                    )


        # Memory ID validation

        id_commands = {

            "VIEW",
            "EDIT",
            "IMPORTANT",
            "UNMARK",
            "ARCHIVE",
            "RESTORE",
            "TRASH",
            "DELETE"

        }


        if name in id_commands:

            memory_id = args[0].upper()

            if not self.ID_PATTERN.fullmatch(memory_id):

                raise SemanticError(
                    "Invalid memory ID. Expected format: M001."
                )


        return command