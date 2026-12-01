# MemoryBox — System Architecture and Automata Theory

## 1. Introduction

MemoryBox is designed using a modular software architecture. Each major responsibility is separated into an independent module.

The application consists of the following major components:

1. User Interface
2. Compiler and Command Processing
3. Core Application Logic
4. Services
5. Data Models
6. Storage System

The architecture improves readability, maintainability, testing, and future extensibility.

---

## 2. System Architecture

```text
                  USER
                   |
          +--------+--------+
          |                 |
          v                 v
    Graphical UI        Command Line UI
    (gui.py)            (cli.py)
          |                 |
          +--------+--------+
                   |
                   v
          Command Processing
                   |
                   v
             Compiler
       +-----------+-----------+
       |           |           |
       v           v           v
     Lexer       Parser    Semantic
                           Analyzer
                   |
                   v
          Command Processor
                   |
                   v
           Core Application
       +-----------+-----------+
       |           |           |
       v           v           v
 Memory Manager State Engine Services
       |           |           |
       +-----------+-----------+
                   |
                   v
             Data Models
                   |
                   v
             JSON Storage
                   |
                   v
            memories.json
```

---

## 3. Main Modules

### 3.1 User Interface Layer

The interface layer allows users to interact with MemoryBox.

It contains:

- `gui.py`: Graphical interface.
- `cli.py`: Command-line interface.
- `display.py`: Formatting and displaying information.

The interface communicates with the application logic rather than directly managing persistent data.

### 3.2 Compiler Layer

The compiler layer processes structured user commands.

It contains:

- Lexer
- Token definitions
- Parser
- Grammar definitions
- Semantic analyzer

Its responsibility is to transform raw command text into a validated command representation.

### 3.3 Core Layer

The core layer contains the main application logic.

**MemoryManager**

Responsible for creating, retrieving, updating, organizing, and managing memory records.

**StateEngine**

Responsible for validating memory lifecycle transitions according to the Finite State Machine.

**CommandProcessor**

Connects the compiler pipeline with the application operations.

### 3.4 Services Layer

The services layer provides additional application functionality.

- SearchService: Searches memory records.
- TimelineService: Organizes memories by date.
- SummaryService: Produces summary information.

### 3.5 Models Layer

The models layer defines the application's structured data.

- `memory.py`: Memory data model.
- `enums.py`: Categories, moods, states, and actions.
- `command.py`: Structured command representation.

### 3.6 Storage Layer

The storage layer manages persistent data.

MemoryBox uses JSON storage through:

```text
storage/json_storage.py
```

The main data file is:

```text
data/memories.json
```

---

# 4. Automata Theory Implementation

## 4.1 Overview

MemoryBox applies the concept of a Finite State Machine to manage the lifecycle of each memory.

A memory does not move between lifecycle states arbitrarily. Its state changes only when a permitted action is performed.

The StateEngine checks whether a requested transition is valid.

## 4.2 Finite State Machine Definition

A Finite State Machine can be represented as:

\[
M = (Q, \Sigma, \delta, q_0, F)
\]

Where:

- \(Q\) is the set of states.
- \(\Sigma\) is the set of input actions.
- \(\delta\) is the transition function.
- \(q_0\) is the initial state.
- \(F\) is the set of accepting or designated states.

For MemoryBox, the lifecycle model is represented by:

### Set of States

\[
Q = \{NEW, ACTIVE, ARCHIVED, TRASHED\}
\]

### Set of Actions

\[
\Sigma = \{ACTIVATE, ARCHIVE, RESTORE, TRASH\}
\]

### Initial State

\[
q_0 = NEW
\]

The transition function determines the next state based on the current state and requested action.

MemoryBox does not use a conventional accepting-state condition to determine whether the application is complete. Instead, the FSM is used as a lifecycle-control mechanism.

## 4.3 State Descriptions

| State | Description |
|---|---|
| NEW | A newly created memory |
| ACTIVE | A memory currently available for normal use |
| ARCHIVED | A memory moved out of the active collection |
| TRASHED | A memory moved to the trash |

## 4.4 Transition Table

| Current State | Action | Next State |
|---|---|---|
| NEW | ACTIVATE | ACTIVE |
| NEW | TRASH | TRASHED |
| ACTIVE | ARCHIVE | ARCHIVED |
| ACTIVE | TRASH | TRASHED |
| ARCHIVED | RESTORE | ACTIVE |
| ARCHIVED | TRASH | TRASHED |
| TRASHED | RESTORE | ACTIVE |

Any transition not listed in the table is invalid.

For example:

- NEW → ARCHIVED is not permitted.
- ARCHIVED → NEW is not permitted.
- ACTIVE → NEW is not permitted.

The StateEngine rejects invalid transitions.

## 4.5 State Diagram

```text
                  ACTIVATE
             +---------------->
             |                  |
             |                  v
          +-----+            +--------+
          | NEW |            | ACTIVE |
          +-----+            +--------+
             |                  |
             | TRASH            | ARCHIVE
             |                  |
             v                  v
          +--------+        +----------+
          | TRASHED |<-------| ARCHIVED |
          +--------+  TRASH +----------+
              |                  |
              | RESTORE          | RESTORE
              |                  |
              +--------+---------+
                       |
                       v
                    ACTIVE
```

The diagram represents the permitted transitions. The complete transition table should be treated as the authoritative definition.

## 4.6 Importance Flag

MemoryBox also supports marking a memory as important.

The importance flag is separate from the lifecycle state.

A memory can be important while remaining ACTIVE or ARCHIVED.

Therefore, importance is not treated as an additional FSM state.

This separation avoids unnecessary complexity in the state machine.

## 4.7 Implementation

The FSM is implemented in:

```text
core/state_engine.py
```

The state definitions and action definitions are maintained in:

```text
models/enums.py
```

The MemoryManager communicates with the StateEngine when a memory lifecycle operation is requested.

## 4.8 Example Scenario

Suppose a user creates a memory.

1. The memory is created with the NEW state.
2. The user activates it.
3. The StateEngine validates NEW → ACTIVE.
4. The memory becomes ACTIVE.
5. The user archives it.
6. The StateEngine validates ACTIVE → ARCHIVED.
7. The memory becomes ARCHIVED.
8. The user restores it.
9. The StateEngine validates ARCHIVED → ACTIVE.
10. The memory returns to ACTIVE.

If the user requests an invalid transition, the operation is rejected.

## 4.9 Conclusion

The Finite State Machine provides a structured and predictable way to control memory lifecycle operations.

It prevents invalid state changes and demonstrates the practical application of Automata Theory within a software system.