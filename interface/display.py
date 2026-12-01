"""
MemoryBox - Display Utilities
"""


from config import (
    APP_SEPARATOR,
    SECTION_SEPARATOR
)


def banner():

    return (

        f"{APP_SEPARATOR}\n"

        "                  MEMORYBOX\n"

        "        Your small moments, organized.\n"

        f"{APP_SEPARATOR}"

    )


def memory_table(memories):

    if not memories:

        return "No memories found."


    header = (

        "ID    | DATE       | TITLE                          | "
        "CATEGORY    | MOOD     | STATUS"

    )


    lines = [

        header,

        SECTION_SEPARATOR

    ]


    for memory in memories:

        title = memory.title[:30]


        importance = (

            " *"

            if memory.is_important

            else ""

        )


        line = (

            f"{memory.id:<5} | "

            f"{memory.date:<10} | "

            f"{title:<30} | "

            f"{memory.category.value:<11} | "

            f"{memory.mood.value:<8} | "

            f"{memory.status.value}"

            f"{importance}"

        )


        lines.append(line)


    return "\n".join(lines)


def memory_details(memory):

    return (

        f"ID          : {memory.id}\n"

        f"Title       : {memory.title}\n"

        f"Description : {memory.description}\n"

        f"Date        : {memory.date}\n"

        f"Category    : {memory.category.value}\n"

        f"Mood        : {memory.mood.value}\n"

        f"Status      : {memory.status.value}\n"

        f"Important   : "
        f"{'Yes' if memory.is_important else 'No'}"

    )