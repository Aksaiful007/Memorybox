# MemoryBox — Compiler Design Documentation

## 1. Introduction

MemoryBox includes a custom command-processing system that allows users to interact with the application through structured commands.

The command-processing system is inspired by the major phases of compiler design.

A traditional compiler translates source code into a form that can be executed by a target system. MemoryBox uses a simplified compiler-style pipeline to transform user-entered command text into validated application operations.

The implementation is divided into the following stages:

1. Lexical Analysis
2. Syntax Analysis
3. Semantic Analysis
4. Command Processing
5. Execution

The compiler-related modules are located in the `compiler/` directory.

---

## 2. Compiler Architecture

The overall processing pipeline is:

```text
        User Input
            |
            v
    +---------------+
    |     Lexer     |
    +---------------+
            |
            v
       Token Stream
            |
            v
    +---------------+
    |     Parser    |
    +---------------+
            |
            v
     Parsed Command
            |
            v
    +-------------------+
    | Semantic Analyzer |
    +-------------------+
            |
            v
    Validated Command
            |
            v
    +-------------------+
    | Command Processor |
    +-------------------+
            |
            v
     Application Logic
            |
            v
       Final Result
```

Each stage performs a separate responsibility.

---

## 3. Lexical Analysis

### 3.1 Purpose

Lexical analysis is the first stage of the command-processing pipeline.

The lexer receives the raw command string and divides it into smaller meaningful units called tokens.

For example, a command containing a command name, memory identifier, and quoted text must be separated without breaking the quoted text into unrelated pieces.

### 3.2 Implementation

The lexer is implemented in:

```text
compiler/lexer.py
```

Token definitions are maintained in:

```text
compiler/tokens.py
```

### 3.3 Responsibilities

The lexer is responsible for:

- Reading the raw input string.
- Identifying command components.
- Separating individual tokens.
- Preserving quoted text as a single token.
- Producing a token sequence for the parser.

### 3.4 Example

Consider the following illustrative input:

```text
EDIT M001 TITLE "My First Memory"
```

The lexer separates the input into tokens conceptually equivalent to:

```text
EDIT
M001
TITLE
My First Memory
```

The quoted title remains one logical token, even though it contains spaces.

### 3.5 Importance

Without lexical analysis, the application would have difficulty distinguishing between command arguments and multi-word text values.

The lexer provides a structured token stream for the next stage.

---

## 4. Syntax Analysis

### 4.1 Purpose

Syntax analysis checks whether the sequence of tokens follows the command structure defined by the application.

The parser receives tokens from the lexer and determines whether they form a valid command.

### 4.2 Implementation

The parser is implemented in:

```text
compiler/parser.py
```

Command grammar definitions are maintained in:

```text
compiler/grammar.py
```

### 4.3 Responsibilities

The parser is responsible for:

- Receiving the token sequence.
- Identifying the command name.
- Extracting command arguments.
- Checking the structural arrangement of tokens.
- Producing a structured parsed-command object.
- Reporting syntax-related errors.

### 4.4 Example

Illustrative command:

```text
EDIT M001 TITLE "My First Memory"
```

The parser identifies:

| Element | Value |
|---|---|
| Command | EDIT |
| Argument 1 | M001 |
| Argument 2 | TITLE |
| Argument 3 | My First Memory |

The parser produces a structured representation rather than passing the original text directly to the application logic.

### 4.5 Case-Insensitive Commands

MemoryBox normalizes command names to uppercase during parsing.

Therefore, command names can be entered using different letter cases, provided the remaining syntax is valid.

For example, command names such as:

```text
VIEW
view
View
```

are normalized to the same command name.

---

## 5. Semantic Analysis

### 5.1 Purpose

A command may be structurally valid but still contain invalid arguments.

Semantic analysis checks whether the parsed command makes sense according to the application's rules.

### 5.2 Implementation

The semantic analyzer is implemented in:

```text
compiler/semantic.py
```

### 5.3 Responsibilities

The semantic analyzer checks conditions such as:

- Whether the command is supported.
- Whether the number of arguments is correct.
- Whether a memory identifier follows the expected format.
- Whether a category is valid.
- Whether a mood is valid.
- Whether a field name is supported for editing.
- Whether a supplied value is acceptable for that field.

### 5.4 Example

Consider:

```text
EDIT M001 CATEGORY UNKNOWN
```

The command may have a valid structural arrangement, but `UNKNOWN` is not one of the supported memory categories.

The semantic analyzer should reject the command before it reaches the application operation.

### 5.5 Semantic Validation Examples

| Condition | Validation |
|---|---|
| Unknown command | Reject |
| Incorrect argument count | Reject |
| Invalid memory ID format | Reject |
| Unsupported category | Reject |
| Unsupported mood | Reject |
| Unsupported edit field | Reject |
| Invalid field value | Reject |

The exact validation rules are implemented in `compiler/semantic.py`.

---

## 6. Command Representation

After parsing, the command is represented as a structured object.

The command model is located in:

```text
models/command.py
```

This separates the user's original text from the structured information required by the application.

The command processor can therefore work with a parsed command instead of repeatedly interpreting raw text.

---

## 7. Command Processing and Execution

### 7.1 Purpose

After a command passes lexical, syntactic, and semantic processing, it is sent to the command processor.

### 7.2 Implementation

The command processor is located in:

```text
core/command_processor.py
```

### 7.3 Responsibilities

The command processor coordinates the execution of validated commands.

Depending on the command, it communicates with application components such as:

- MemoryManager
- StateEngine
- SearchService
- TimelineService
- SummaryService
- JSONStorage

For example, a memory editing operation is delegated to the memory manager, while a lifecycle operation is handled through the state engine and memory manager.

### 7.4 Execution Flow

```text
Raw Command
     |
     v
Lexical Analysis
     |
     v
Syntax Analysis
     |
     v
Semantic Analysis
     |
     v
Command Processor
     |
     v
Relevant Application Module
     |
     v
Updated Data / Search Result / Error
```

---

## 8. Error Handling

MemoryBox separates command-processing errors from application-level errors.

Examples include:

| Error Type | Example |
|---|---|
| Lexical error | Invalid or malformed token input |
| Syntax error | Incorrect command structure |
| Semantic error | Unsupported category |
| Application error | Requested memory does not exist |
| State error | Invalid memory lifecycle transition |
| Storage error | Problem loading or saving stored records |

The system reports errors rather than allowing invalid operations to proceed silently.

---

## 9. Compiler Module Responsibilities

| File | Responsibility |
|---|---|
| `lexer.py` | Converts raw command text into tokens |
| `tokens.py` | Defines token-related structures or types |
| `parser.py` | Converts tokens into structured commands |
| `grammar.py` | Defines command grammar or syntax rules |
| `semantic.py` | Validates commands and their arguments |
| `command.py` | Represents structured commands |
| `command_processor.py` | Coordinates validated command execution |

---

## 10. Relationship with Compiler Design Theory

MemoryBox demonstrates several important compiler design concepts.

### Lexical Analysis

The conversion of raw input into tokens.

### Syntax Analysis

The validation of token arrangement according to command grammar.

### Semantic Analysis

The validation of meaning, argument types, allowed values, and application rules.

### Intermediate Representation

The parsed command object acts as a structured representation between parsing and execution.

### Error Detection

Invalid commands are identified at the appropriate processing stage.

---

## 11. Limitations

MemoryBox does not implement a complete general-purpose programming language compiler.

It implements a simplified domain-specific command interpreter inspired by compiler architecture.

It does not generate machine code or translate commands into executable binaries.

Its purpose is to demonstrate compiler phases through a practical command-driven application.

---

## 12. Conclusion

The compiler-style command-processing pipeline is a central academic component of MemoryBox.

By separating lexical analysis, syntax analysis, semantic validation, and command execution, the project demonstrates how compiler design principles can be applied to a real software system.

The modular implementation also makes the command-processing system easier to maintain, test, and extend.