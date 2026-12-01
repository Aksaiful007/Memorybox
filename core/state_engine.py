"""
MemoryBox - Finite State Machine

Controls valid memory lifecycle transitions.
"""


from models.enums import (
    MemoryState,
    MemoryAction
)


class StateTransitionError(ValueError):
    pass


class StateEngine:


    TRANSITIONS = {

        (MemoryState.NEW, MemoryAction.ACTIVATE):
            MemoryState.ACTIVE,

        (MemoryState.NEW, MemoryAction.TRASH):
            MemoryState.TRASHED,

        (MemoryState.ACTIVE, MemoryAction.ARCHIVE):
            MemoryState.ARCHIVED,

        (MemoryState.ACTIVE, MemoryAction.TRASH):
            MemoryState.TRASHED,

        (MemoryState.ARCHIVED, MemoryAction.RESTORE):
            MemoryState.ACTIVE,

        (MemoryState.ARCHIVED, MemoryAction.TRASH):
            MemoryState.TRASHED,

        (MemoryState.TRASHED, MemoryAction.RESTORE):
            MemoryState.ACTIVE

    }


    def transition(self, memory, action):

        current_state = memory.status

        key = (current_state, action)


        if key not in self.TRANSITIONS:

            raise StateTransitionError(

                f"Cannot apply {action.value} "
                f"to a {current_state.value} memory."

            )


        new_state = self.TRANSITIONS[key]


        memory.status = new_state


        return new_state