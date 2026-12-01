# MemoryBox — Digital Memory Manager

**A Command-Driven Digital Memory Organizer Built with Python**

MemoryBox is a desktop-based digital memory management application developed using Python. It allows users to create, organize, search, edit, and manage personal memories through a structured interface.

The project combines concepts from **Compiler Design** and **Automata Theory** with practical Python software development.

It uses a custom command-processing system to interpret user commands and a Finite State Machine (FSM) to control the lifecycle of stored memories.

---

## 1. Project Overview

People often collect important personal experiences, achievements, events, and moments but struggle to organize and retrieve them later.

MemoryBox provides a simple digital environment where users can store these memories, assign categories and moods, mark important memories, and manage their lifecycle.

Each memory contains structured information such as:

- Memory ID
- Title
- Description
- Date
- Category
- Mood
- Lifecycle status
- Importance indicator

The application stores memory records locally using JSON-based persistence.

---

## 2. Main Objectives

The main objectives of MemoryBox are:

1. Develop a practical digital memory management application.
2. Apply compiler design concepts through a custom command-processing pipeline.
3. Demonstrate Finite State Machine concepts through memory lifecycle management.
4. Implement structured data storage and retrieval.
5. Provide searching, filtering, editing, and organization facilities.
6. Build a user-friendly graphical interface.
7. Apply software engineering principles such as modular architecture, validation, error handling, and testing.

---

## 3. Key Features

### Memory Management

- Create new memories.
- View stored memories.
- Edit existing memory information.
- View individual memory details.
- Organize memories using categories and moods.
- Assign unique memory IDs.

### Memory Organization

MemoryBox supports the following categories:

- Education
- Friends
- Family
- Travel
- Achievement
- Personal

Available mood labels:

- Happy
- Sad
- Excited
- Calm
- Neutral

### Importance Management

Users can mark memories as important or remove the important designation later.

Importance is maintained separately from the memory lifecycle status.

### Memory Lifecycle Management

Each memory moves through a controlled lifecycle:

- NEW
- ACTIVE
- ARCHIVED
- TRASHED

The application uses a Finite State Machine to validate lifecycle transitions.

### Search and Filtering

Users can search stored memories and organize the displayed results using available filtering options, including status, category, and mood.

### Timeline

The timeline feature allows users to explore memories according to their dates.

### Dashboard

The dashboard provides an overview of stored memories and selected summary information.

### Trash Management

Trashed memories can be restored or permanently deleted, subject to the application's lifecycle rules.

### Data Persistence

Memory records are stored locally in JSON format.

The application loads saved records when it starts and saves changes to persistent storage.

---

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Main programming language |
| CustomTkinter | Graphical user interface |
| Pillow | Image support for the interface |
| JSON | Local data persistence |
| Regular expressions / string processing | Command tokenization, where implemented |
| Unittest | Automated testing |
| VS Code | Development environment |

---

## 5. Project Architecture

MemoryBox follows a modular architecture.

The application separates data models, compiler components, business logic, services, storage, and user interfaces.

### Project Structure

```text
MemoryBox/
│
├── main.py
├── config.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── data/
│   └── memories.json
│
├── models/
│   ├── __init__.py
│   ├── memory.py
│   ├── enums.py
│   └── command.py
│
├── compiler/
│   ├── __init__.py
│   ├── lexer.py
│   ├── tokens.py
│   ├── parser.py
│   ├── grammar.py
│   └── semantic.py
│
├── core/
│   ├── __init__.py
│   ├── memory_manager.py
│   ├── state_engine.py
│   └── command_processor.py
│
├── services/
│   ├── __init__.py
│   ├── search_service.py
│   ├── timeline_service.py
│   └── summary_service.py
│
├── storage/
│   ├── __init__.py
│   └── json_storage.py
│
├── interface/
│   ├── __init__.py
│   ├── cli.py
│   ├── display.py
│   └── gui.py
│
└── tests/
    ├── __init__.py
    ├── test_memory.py
    ├── test_lexer.py
    ├── test_parser.py
    ├── test_semantic.py
    ├── test_state_engine.py
    ├── test_memory_manager.py
    └── test_storage.py
```

---

## 6. Compiler Design Implementation

One of the main academic aspects of MemoryBox is its custom command-processing system.

Instead of directly executing raw command text, the application processes commands through several stages.

### Compiler Pipeline

```text
User Command
     |
     v
    Lexer
     |
     v
   Tokens
     |
     v
    Parser
     |
     v
Parsed Command
     |
     v
Semantic Analyzer
     |
     v
Validated Command
     |
     v
Command Processor
     |
     v
Application Operation
     |
     v
Result / Error Message
```

The compiler components are implemented inside the `compiler/` directory.

The command-processing logic is coordinated by `core/command_processor.py`.

---

## 7. Automata Theory Implementation

MemoryBox uses a Finite State Machine to manage the lifecycle of individual memories.

Each memory has one lifecycle state:

- NEW
- ACTIVE
- ARCHIVED
- TRASHED

The system only permits valid transitions.

For example:

- A NEW memory can become ACTIVE.
- An ACTIVE memory can become ARCHIVED.
- An ARCHIVED memory can be restored to ACTIVE.
- A TRASHED memory can be restored to ACTIVE.

Invalid transitions are rejected by the state engine.

The implementation is located in:

```text
core/state_engine.py
```

---

## 8. Data Storage

MemoryBox uses a JSON file for local persistence.

The default data file is:

```text
data/memories.json
```

Each memory is stored as a structured record.

The storage module handles:

- Loading saved memories.
- Converting stored records into application objects.
- Saving memory collections.
- Maintaining data across application sessions.

The implementation is located in:

```text
storage/json_storage.py
```

---

## 9. Installation

### Prerequisites

- Python 3 installed.
- Visual Studio Code or another Python development environment.
- pip package manager.

### Step 1: Clone or Download the Project

Place the project folder on your computer.

Open the project folder in VS Code.

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 3: Activate the Virtual Environment

Windows Command Prompt:

```bash
.venv\Scripts\activate
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

If the requirements file is not yet populated, install the GUI dependencies with:

```bash
pip install customtkinter pillow
```

### Step 5: Run the Application

To launch the graphical interface:

```bash
python main.py
```

To launch the command-line interface:

```bash
python main.py --cli
```

---

## 10. Testing

MemoryBox includes automated unit tests using Python's `unittest` framework.

The test modules cover important application components, including:

- Memory models
- Lexer
- Parser
- Semantic analyzer
- State engine
- Memory manager
- JSON storage

Run the test suite from the project root:

```bash
python -m unittest discover -s tests -v
```

The test output displays individual test results and indicates whether the test suite completed successfully.

---

## 11. Error Handling

MemoryBox uses validation and error handling to prevent invalid operations.

Examples include:

- Invalid commands.
- Incorrect command argument counts.
- Invalid categories or moods.
- Invalid memory identifiers.
- Invalid lifecycle transitions.
- Attempts to edit memories that cannot be edited.
- Invalid or missing memory information.

The application reports errors instead of silently accepting invalid operations.

---

## 12. Limitations

The current version is designed as a local, single-user memory management application.

Its limitations include:

- Memory records are stored locally.
- It does not provide cloud synchronization.
- It does not provide multi-user account management.
- Data recovery depends on the availability of the local storage file.
- It is not designed as an encrypted or secure personal vault.

These limitations can be considered in future development.

---

## 13. Future Improvements

Possible future improvements include:

1. Cloud-based synchronization.
2. User authentication.
3. Encrypted memory storage.
4. Image and attachment support.
5. Advanced search.
6. Memory export and backup.
7. Notification and reminder functionality.
8. AI-assisted memory organization.
9. Advanced timeline visualization.
10. Cross-platform packaging.

---

## 14. Academic Concepts Demonstrated

| Subject | Implementation |
|---|---|
| Compiler Design | Lexer, parser, semantic analyzer, grammar, command processing |
| Automata Theory | Finite State Machine for memory lifecycle |
| Data Structures | Objects, lists, dictionaries and structured records |
| File Handling | JSON-based persistence |
| Software Engineering | Modular architecture and separation of responsibilities |
| Software Testing | Unit testing and integration testing |

---

## 15. Conclusion

MemoryBox demonstrates how theoretical concepts from Compiler Design and Automata Theory can be applied to a practical software application.

The project combines a custom command-processing pipeline, a finite-state-based lifecycle management system, persistent data storage, and a graphical user interface.

It provides a practical example of applying academic concepts to solve an everyday organizational problem.

---

**Project:** MemoryBox — Digital Memory Manager  
**Language:** Python  
**Interface:** CustomTkinter  

**Storage:** JSON  
**Architecture:** Modular  
**Academic Focus:** Compiler Design and Automata Theory