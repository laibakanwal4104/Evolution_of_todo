# Quickstart: Phase I Console Todo Application

**Branch**: `001-phase1-console-todo`
**Date**: 2025-12-29

## Prerequisites

- Python 3.11 or higher
- Terminal/console with standard input/output support

## Installation

```bash
# Clone the repository (if not already cloned)
git clone <repository-url>
cd todo_console

# Switch to the feature branch
git checkout 001-phase1-console-todo

# No dependencies to install - uses Python standard library only
```

## Running the Application

```bash
# From repository root
python -m src.cli.app

# Or directly
python src/cli/app.py
```

## Basic Usage

### Starting the Application

When you run the application, you'll see the main menu:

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

Enter your choice (1-7):
```

### Adding Your First Task

1. Type `1` and press Enter
2. Enter a task title (e.g., "Buy groceries")
3. Press Enter to confirm

```
Enter your choice (1-7): 1

--- Add New Task ---
Enter task title: Buy groceries

Task added successfully!
ID: 1
Title: Buy groceries
Status: Incomplete

Press Enter to continue...
```

### Viewing All Tasks

1. Type `2` and press Enter

```
Enter your choice (1-7): 2

--- Your Tasks ---
ID  | Status     | Title
----|------------|---------------------------
1   | Incomplete | Buy groceries

Total: 1 tasks (0 complete, 1 incomplete)

Press Enter to continue...
```

### Marking a Task Complete

1. Type `5` and press Enter
2. Enter the task ID (e.g., `1`)

```
Enter your choice (1-7): 5

--- Mark Task Complete ---
Enter task ID: 1

Task marked as complete!

Press Enter to continue...
```

### Updating a Task

1. Type `3` and press Enter
2. Enter the task ID
3. Enter the new title

```
Enter your choice (1-7): 3

--- Update Task ---
Enter task ID: 1
Current title: Buy groceries
Enter new title: Buy organic groceries

Task updated successfully!

Press Enter to continue...
```

### Deleting a Task

1. Type `4` and press Enter
2. Enter the task ID

```
Enter your choice (1-7): 4

--- Delete Task ---
Enter task ID: 1

Task deleted successfully!

Press Enter to continue...
```

### Exiting the Application

1. Type `7` and press Enter

```
Enter your choice (1-7): 7

WARNING: All tasks will be lost (no persistence in Phase I).

Thank you for using Todo Application!
Goodbye!
```

## Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src --cov-report=term-missing

# Run specific test file
pytest tests/unit/test_task.py

# Run specific test
pytest tests/unit/test_task_manager.py::test_add_task
```

## Project Structure

```
todo_console/
├── src/
│   ├── __init__.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── task.py           # Task dataclass
│   ├── services/
│   │   ├── __init__.py
│   │   └── task_manager.py   # Business logic
│   └── cli/
│       ├── __init__.py
│       └── app.py            # Main application entry
├── tests/
│   ├── __init__.py
│   ├── unit/
│   │   ├── __init__.py
│   │   ├── test_task.py
│   │   └── test_task_manager.py
│   └── integration/
│       ├── __init__.py
│       └── test_cli.py
├── specs/
│   └── 001-phase1-console-todo/
│       ├── spec.md
│       ├── plan.md
│       └── ...
└── pyproject.toml
```

## Troubleshooting

### "Invalid input" error

Make sure you're entering a single number (1-7) for menu choices, or a valid integer for task IDs.

### "Task not found" error

The task ID you entered doesn't exist. Use option 2 (View Tasks) to see all available task IDs.

### Tasks disappeared after restart

This is expected behavior for Phase I. All tasks are stored in memory only and will be lost when the application exits. Persistence is planned for Phase II.

## Limitations (Phase I)

- **No persistence**: Tasks are lost when application exits
- **No categories/tags**: Tasks only have title and completion status
- **No due dates**: No time-based features
- **No search/filter**: Must view all tasks to find one
- **Single user**: No authentication or user management

These limitations will be addressed in subsequent phases.

## What's Next

After completing Phase I:
- **Phase II**: API layer with database persistence (FastAPI, SQLModel, Neon DB)
- **Phase III**: AI agent integration (OpenAI Agents SDK, MCP)
- **Phase IV**: Web frontend (Next.js)
- **Phase V**: Cloud-native deployment (Docker, Kubernetes, Kafka, Dapr)
