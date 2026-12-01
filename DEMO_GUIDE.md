# MemoryBox — Project Demonstration Guide

## 1. Introduction

Good morning/afternoon.

Today, I am presenting our project, **MemoryBox — Digital Memory Manager**.

MemoryBox is a Python-based application designed to help users create, organize, search, edit, and manage personal memories.

The project combines concepts from Compiler Design and Automata Theory with practical software development.

The main objective was not only to build a memory management application but also to demonstrate how theoretical concepts can be applied to a real-world software system.

## 2. Technology Overview

The application is developed using Python.

It uses:

- CustomTkinter for the graphical interface.
- JSON for local data storage.
- A custom compiler-style command-processing pipeline.
- A Finite State Machine for memory lifecycle management.
- Python unittest for automated testing.

## 3. Demonstration Sequence

### Step 1: Launch the Application

Run:

```bash
python main.py
```

Show the Lavender Breeze graphical interface.

Explain the dashboard and navigation sidebar.

### Step 2: Dashboard

Show the dashboard.

Explain that it provides an overview of stored memories and summary information.

### Step 3: Create a Memory

Navigate to the memory creation interface.

Create a sample memory with:

- A title.
- A description.
- A date.
- A category.
- A mood.

Save the memory.

Explain that each memory receives a unique identifier and is initially created in the NEW state.

### Step 4: View and Edit a Memory

Open the memory details.

Demonstrate editing its title or description.

Explain that the MemoryManager handles memory updates and validation.

### Step 5: Importance Management

Mark the memory as important.

Open the Important section.

Explain that importance is maintained separately from the lifecycle state.

### Step 6: Search and Filtering

Search for a memory.

Demonstrate available filters, such as category, mood, and status.

Explain that the SearchService helps retrieve matching records.

### Step 7: Timeline

Open the Timeline section.

Explain how memories can be explored according to their dates.

### Step 8: Demonstrate the FSM

Demonstrate the memory lifecycle:

```text
NEW → ACTIVE → ARCHIVED → ACTIVE
```

If appropriate, demonstrate:

```text
ACTIVE → TRASHED → ACTIVE
```

Explain that the StateEngine checks whether each transition is valid.

### Step 9: Trash Management

Move an eligible memory to the trash.

Demonstrate restoring it.

Explain the permanent deletion option.

### Step 10: Command-Line Interface

Close the graphical interface and run:

```bash
python main.py --cli
```

Demonstrate the HELP command and selected supported operations.

Explain that command text is processed through the lexer, parser, and semantic analyzer before execution.

Use the actual command syntax displayed by your application's HELP output.

### Step 11: Explain the Compiler Pipeline

Show the compiler directory.

Briefly explain:

1. Lexer — converts raw command text into tokens.
2. Parser — checks command structure.
3. Semantic Analyzer — validates command meaning and arguments.
4. Command Processor — executes validated commands through the application logic.

### Step 12: Explain JSON Persistence

Show:

```text
data/memories.json
```

Explain that the application stores memory information locally and loads it when the application starts.

### Step 13: Testing

Run:

```bash
python -m unittest discover -s tests -v
```

Show the test results.

Explain that the project includes tests for the lexer, parser, semantic analyzer, state engine, memory manager, memory model, and storage.

## 4. Conclusion

MemoryBox demonstrates how Compiler Design and Automata Theory can be integrated into a practical Python application.

The compiler-inspired pipeline processes user commands, while the Finite State Machine controls the lifecycle of memories.

The project also demonstrates modular architecture, persistent storage, validation, error handling, and graphical user interface development.

Thank you.