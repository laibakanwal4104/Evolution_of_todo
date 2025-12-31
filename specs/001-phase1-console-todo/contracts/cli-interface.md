# CLI Interface Contract: Phase I Console Todo Application

**Branch**: `001-phase1-console-todo`
**Date**: 2025-12-29
**Type**: Console Application (no REST API in Phase I)

## Overview

Phase I exposes functionality through an interactive console menu. This document defines the CLI contract - the user-facing interface that must be honored by the implementation.

## Menu Contract

### Main Menu

**Display Format**:
```
=================================
       TODO APPLICATION
         Phase I
=================================

1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Mark Task Incomplete
7. Exit

Enter your choice (1-7): _
```

**Input**: Single character/number followed by Enter
**Valid Inputs**: "1", "2", "3", "4", "5", "6", "7"
**Invalid Input Response**: "Invalid input. Please enter a number between 1 and 7."

## Operation Contracts

### 1. Add Task

**Trigger**: Menu choice "1"

**Prompt Sequence**:
```
--- Add New Task ---
Enter task title: _
```

**Input Contract**:
| Input | Validation | Response |
|-------|------------|----------|
| Valid title (1-200 chars) | Accept | Success message with ID |
| Empty/whitespace | Reject | "Task title cannot be empty" |
| > 200 characters | Truncate | Truncation warning + success |

**Success Output**:
```
Task added successfully!
ID: {id}
Title: {title}
Status: Incomplete

Press Enter to continue...
```

### 2. View Tasks

**Trigger**: Menu choice "2"

**No Input Required**

**Output Contract (with tasks)**:
```
--- Your Tasks ---
ID  | Status     | Title
----|------------|---------------------------
{id}| {status}   | {title}
...

Total: {n} tasks ({complete} complete, {incomplete} incomplete)

Press Enter to continue...
```

**Output Contract (empty list)**:
```
--- Your Tasks ---
No tasks found. Add a task to get started.

Press Enter to continue...
```

**Formatting Rules**:
- ID column: 3 characters, left-aligned
- Status column: 10 characters ("Complete" or "Incomplete")
- Title column: remaining width, truncated if necessary
- Tasks ordered by creation time (ID order)

### 3. Update Task

**Trigger**: Menu choice "3"

**Prompt Sequence**:
```
--- Update Task ---
Enter task ID: _
Current title: {current_title}
Enter new title: _
```

**Input Contract**:
| Input | Validation | Response |
|-------|------------|----------|
| Valid ID + valid title | Accept | "Task updated successfully!" |
| Invalid ID format | Reject | "Invalid input. Please enter a number." |
| Non-existent ID | Reject | "Error: Task not found. Please enter a valid task ID." |
| Empty new title | Reject | "Task title cannot be empty" (original preserved) |

### 4. Delete Task

**Trigger**: Menu choice "4"

**Prompt Sequence**:
```
--- Delete Task ---
Enter task ID: _
```

**Input Contract**:
| Input | Validation | Response |
|-------|------------|----------|
| Valid existing ID | Accept | "Task deleted successfully!" |
| Invalid ID format | Reject | "Invalid input. Please enter a number." |
| Non-existent ID | Reject | "Error: Task not found. Please enter a valid task ID." |

### 5. Mark Task Complete

**Trigger**: Menu choice "5"

**Prompt Sequence**:
```
--- Mark Task Complete ---
Enter task ID: _
```

**Input Contract**:
| Input | Validation | Response |
|-------|------------|----------|
| Valid existing ID | Accept | "Task marked as complete!" |
| Invalid ID format | Reject | "Invalid input. Please enter a number." |
| Non-existent ID | Reject | "Error: Task not found. Please enter a valid task ID." |
| Already complete | Accept | "Task marked as complete!" (idempotent) |

### 6. Mark Task Incomplete

**Trigger**: Menu choice "6"

**Prompt Sequence**:
```
--- Mark Task Incomplete ---
Enter task ID: _
```

**Input Contract**:
| Input | Validation | Response |
|-------|------------|----------|
| Valid existing ID | Accept | "Task marked as incomplete!" |
| Invalid ID format | Reject | "Invalid input. Please enter a number." |
| Non-existent ID | Reject | "Error: Task not found. Please enter a valid task ID." |
| Already incomplete | Accept | "Task marked as incomplete!" (idempotent) |

### 7. Exit

**Trigger**: Menu choice "7"

**No Additional Input Required**

**Output Contract**:
```
WARNING: All tasks will be lost (no persistence in Phase I).

Thank you for using Todo Application!
Goodbye!
```

**Behavior**: Application terminates with exit code 0

## Error Message Catalog

| Error Code | Message | Trigger |
|------------|---------|---------|
| E001 | "Invalid input. Please enter a number between 1 and 7." | Invalid menu choice |
| E002 | "Invalid input. Please enter a number." | Non-numeric ID input |
| E003 | "Error: Task not found. Please enter a valid task ID." | ID doesn't exist |
| E004 | "Task title cannot be empty" | Empty/whitespace title |
| E005 | "Title truncated to 200 characters." | Title exceeds limit (warning, not error) |

## Session Flow

```
Application Start
       |
       v
  Display Menu
       |
       +<-------------------+
       |                    |
       v                    |
  Get User Input            |
       |                    |
       v                    |
  Validate Choice           |
       |                    |
   +---+---+                |
   |       |                |
Valid   Invalid             |
   |       |                |
   v       v                |
Execute  Show Error         |
Action      |               |
   |        +---------------+
   |
   v
Choice = Exit?
   |
   +---+---+
   |       |
  Yes      No
   |       |
   v       +----------------+
Show Warning                |
& Goodbye                   |
   |
   v
Application Exit (code 0)
```

## Testing Contract

Each operation MUST be testable with the following scenarios:

| Operation | Happy Path | Error Path 1 | Error Path 2 |
|-----------|------------|--------------|--------------|
| Add Task | Valid title creates task | Empty title rejected | Long title truncated |
| View Tasks | Shows all tasks | Empty list message | - |
| Update Task | Changes title | Invalid ID rejected | Empty title rejected |
| Delete Task | Removes task | Invalid ID rejected | - |
| Mark Complete | Sets completed=True | Invalid ID rejected | - |
| Mark Incomplete | Sets completed=False | Invalid ID rejected | - |
| Exit | Terminates cleanly | - | - |
