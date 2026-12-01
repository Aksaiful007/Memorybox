"""
MemoryBox - Command Grammar
"""


GRAMMAR = r"""

COMMAND :=
    SAVE
    | LIST
    | VIEW
    | SEARCH
    | FILTER
    | IMPORTANT
    | UNMARK
    | ARCHIVE
    | RESTORE
    | TRASH
    | DELETE
    | TIMELINE
    | SUMMARY
    | HELP
    | QUIT


SAVE :=
    SAVE STRING STRING DATE CATEGORY MOOD

EDIT_COMMAND       -> EDIT MEMORY_ID EDIT_FIELD EDIT_VALUE

EDIT_FIELD         -> TITLE
                    | DESCRIPTION
                    | DATE
                    | CATEGORY
                    | MOOD

EDIT_VALUE         -> STRING
                    | DATE
                    | WORD
LIST :=
    LIST [ACTIVE | ARCHIVED | TRASHED | ALL]


VIEW :=
    VIEW MEMORY_ID


SEARCH :=
    SEARCH SEARCH_TEXT


FILTER :=
    FILTER FIELD VALUE


IMPORTANT :=
    IMPORTANT MEMORY_ID


UNMARK :=
    UNMARK MEMORY_ID


ARCHIVE :=
    ARCHIVE MEMORY_ID


RESTORE :=
    RESTORE MEMORY_ID


TRASH :=
    TRASH MEMORY_ID


DELETE :=
    DELETE MEMORY_ID


TIMELINE :=
    TIMELINE


SUMMARY :=
    SUMMARY


HELP :=
    HELP


QUIT :=
    QUIT

"""