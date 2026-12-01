# MemoryBox — Software Testing and Validation

## 1. Introduction

Testing is an important part of the MemoryBox development process.

The purpose of testing is to verify that individual components work correctly and that the complete application behaves as expected.

MemoryBox uses Python's built-in `unittest` framework for automated testing.

Manual testing is also performed through the graphical and command-line interfaces.

---

## 2. Testing Objectives

The testing process aims to verify:

1. Correct creation and management of memories.
2. Proper token generation by the lexer.
3. Correct command parsing.
4. Semantic validation of commands.
5. Valid and invalid FSM transitions.
6. Correct JSON data persistence.
7. Proper application error handling.
8. Successful integration of the application modules.
9. Correct behavior of the graphical interface.

---

## 3. Automated Test Structure

The automated tests are stored in:

```text
tests/
```

| Test File | Testing Responsibility |
|---|---|
| `test_memory.py` | Memory model behavior |
| `test_lexer.py` | Lexical analysis |
| `test_parser.py` | Syntax analysis |
| `test_semantic.py` | Semantic validation |
| `test_state_engine.py` | FSM transitions |
| `test_memory_manager.py` | Memory management operations |
| `test_storage.py` | JSON storage operations |

---

## 4. Running Automated Tests

Open a terminal in the project root and execute:

```bash
python -m unittest discover -s tests -v
```

The command discovers and executes the test modules inside the `tests` directory.

A successful test is reported as `ok`.

The final test summary indicates whether the test suite completed successfully.

---

## 5. Functional Test Scenarios

The following scenarios describe the main functional tests performed on the application.

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| TC-01 | Create a memory with valid information | Memory is created successfully |
| TC-02 | Create a memory with invalid category | Validation error is displayed |
| TC-03 | View stored memories | Available memories are displayed |
| TC-04 | Edit a memory title | Title is updated |
| TC-05 | Edit a memory description | Description is updated |
| TC-06 | Mark a memory as important | Important flag is enabled |
| TC-07 | Remove important designation | Important flag is disabled |
| TC-08 | Archive an ACTIVE memory | Memory becomes ARCHIVED |
| TC-09 | Restore an ARCHIVED memory | Memory becomes ACTIVE |
| TC-10 | Move an eligible memory to trash | Memory becomes TRASHED |
| TC-11 | Restore a TRASHED memory | Memory becomes ACTIVE |
| TC-12 | Permanently delete a trashed memory | Memory is removed permanently |
| TC-13 | Search for a memory | Matching results are returned |
| TC-14 | Filter memories | Results follow the selected filters |
| TC-15 | View the timeline | Memories are organized by date |
| TC-16 | Restart the application | Previously saved memories are loaded |

These are functional test scenarios, not a claim that every scenario is represented by a separate automated unit test.

---

## 6. Compiler Testing

The compiler pipeline is tested in separate stages.

### 6.1 Lexer Testing

The lexer is tested to verify:

- Token separation.
- Quoted text handling.
- Multi-word arguments.
- Valid token generation.
- Handling of malformed input.

### 6.2 Parser Testing

The parser is tested to verify:

- Command identification.
- Argument extraction.
- Command normalization.
- Valid command structure.
- Syntax error detection.

### 6.3 Semantic Analyzer Testing

The semantic analyzer is tested to verify:

- Supported command validation.
- Argument count validation.
- Memory ID validation.
- Category validation.
- Mood validation.
- Edit field validation.
- Invalid argument rejection.

---

## 7. FSM Testing

The StateEngine is tested with both valid and invalid transitions.

### Valid Transition Tests

| Initial State | Action | Expected State |
|---|---|---|
| NEW | ACTIVATE | ACTIVE |
| NEW | TRASH | TRASHED |
| ACTIVE | ARCHIVE | ARCHIVED |
| ACTIVE | TRASH | TRASHED |
| ARCHIVED | RESTORE | ACTIVE |
| ARCHIVED | TRASH | TRASHED |
| TRASHED | RESTORE | ACTIVE |

### Invalid Transition Tests

Examples of transitions that should be rejected:

| Initial State | Action | Expected Result |
|---|---|---|
| NEW | ARCHIVE | Rejected |
| ACTIVE | RESTORE | Rejected |
| ARCHIVED | ACTIVATE | Rejected |
| TRASHED | ARCHIVE | Rejected |

---

## 8. Storage Testing

The storage system is tested to verify:

- Correct saving of memory records.
- Correct loading of saved records.
- Preservation of memory attributes.
- Correct handling of an empty collection.
- Persistence across application restarts.

The storage module uses JSON for persistent data.

---

## 9. GUI Manual Testing

The graphical interface is tested manually.

Important scenarios include:

1. Opening the application.
2. Navigating between dashboard pages.
3. Creating a memory.
4. Editing a memory.
5. Viewing memory details.
6. Searching for memories.
7. Applying filters.
8. Marking memories as important.
9. Archiving memories.
10. Restoring memories.
11. Moving memories to trash.
12. Permanently deleting trashed memories.
13. Refreshing dashboard information after operations.

---

## 10. Error Handling Tests

The application is expected to handle invalid operations safely.

Examples:

- Unsupported commands.
- Missing arguments.
- Invalid memory IDs.
- Invalid categories.
- Invalid moods.
- Invalid lifecycle transitions.
- Editing a trashed memory.
- Attempting to retrieve a nonexistent memory.

The application should display an appropriate error rather than silently performing an invalid operation.

---

## 11. Test Execution Record

The project was tested during development using the automated test suite and manual application scenarios.

At an earlier testing checkpoint, the automated suite completed with 19 passing tests.

Subsequent development included additional GUI functionality and manual scenario testing. The current submission test count should be recorded by running the complete test suite again immediately before submission.

### Final Test Record

| Item | Result |
|---|---|
| Automated unit tests | Record final result after running the suite |
| GUI manual testing | Scenarios tested successfully during development |
| Memory lifecycle testing | Valid and invalid transitions checked |
| Data persistence | Tested |
| Search and filtering | Tested |
| Editing and importance management | Tested |

---

## 12. Conclusion

The testing process helps ensure that MemoryBox performs its main operations correctly.

Unit testing validates individual components, while manual testing verifies the complete application workflow.

Together, these testing methods improve reliability and help identify errors before project submission.