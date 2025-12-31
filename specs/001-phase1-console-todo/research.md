# Research: Phase I Console Todo Application

**Branch**: `001-phase1-console-todo`
**Date**: 2025-12-29
**Status**: Complete

## Overview

Phase I is a deliberately simple console application with no external dependencies. Research focuses on Python standard library patterns for the required functionality.

## Research Items

### 1. In-Memory Data Storage Pattern

**Decision**: Use Python `dict` with integer keys for O(1) lookup by ID

**Rationale**:
- Dictionary provides O(1) access by task ID (FR-009 validation requirement)
- Simple iteration for list display (FR-003)
- Native Python type, no dependencies
- Memory efficient for expected scale (100 tasks per SC-007)

**Alternatives Considered**:
| Alternative | Rejected Because |
|-------------|------------------|
| List with linear search | O(n) lookup for updates/deletes; ID management complex |
| SQLite in-memory | Over-engineered for Phase I; violates "no databases" constraint |
| dataclasses with list | Same O(n) issues as plain list |

### 2. Task ID Generation Strategy

**Decision**: Auto-incrementing integer counter starting at 1

**Rationale**:
- Simple, predictable IDs for user input (FR-002)
- Counter persists in module scope during runtime
- IDs never reused (spec assumption)
- Human-readable for CLI interaction

**Implementation**:
```python
class TaskManager:
    def __init__(self):
        self._next_id = 1
        self._tasks = {}

    def add_task(self, title: str) -> Task:
        task = Task(id=self._next_id, title=title)
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task
```

**Alternatives Considered**:
| Alternative | Rejected Because |
|-------------|------------------|
| UUID | Not user-friendly for CLI input |
| Hash-based ID | Overcomplicated for in-memory use |
| Reusing deleted IDs | Explicitly excluded in spec assumptions |

### 3. CLI Menu Loop Pattern

**Decision**: Infinite loop with dispatch table pattern

**Rationale**:
- Clean separation of menu display and action handlers
- Easy to extend (though not needed for Phase I)
- Standard console application pattern
- Supports FR-014 (return to menu after each operation)

**Implementation Pattern**:
```python
def main():
    manager = TaskManager()
    handlers = {
        "1": lambda: add_task(manager),
        "2": lambda: view_tasks(manager),
        # ... etc
        "7": lambda: exit_app(manager),
    }

    while True:
        display_menu()
        choice = input("Enter your choice (1-7): ").strip()
        handler = handlers.get(choice)
        if handler:
            result = handler()
            if result == "EXIT":
                break
        else:
            print("Invalid input...")
```

### 4. Input Validation Approach

**Decision**: Validate at CLI layer before passing to business logic

**Rationale**:
- Separation of concerns (CLI handles user interaction)
- Business logic (TaskManager) receives only valid data
- Consistent error message formatting at CLI layer
- Supports FR-008, FR-009, FR-010

**Validation Rules**:
| Input Type | Validation | Error Message |
|------------|------------|---------------|
| Menu choice | Must be 1-7 | "Invalid input. Please enter a number between 1 and 7." |
| Task ID | Must be numeric, must exist | "Invalid input. Please enter a number." / "Task not found..." |
| Task title | Non-empty, max 200 chars | "Task title cannot be empty" / truncation warning |

### 5. Module/File Organization

**Decision**: Three-module structure with clear responsibilities

**Rationale**:
- Constitution requires separation of concerns (Principle V)
- Enables unit testing of business logic independent of CLI
- Prepares codebase for Phase II expansion (API layer)
- Follows Python package conventions

**Structure**:
```
src/
├── __init__.py
├── models/
│   ├── __init__.py
│   └── task.py          # Task dataclass
├── services/
│   ├── __init__.py
│   └── task_manager.py  # Business logic
└── cli/
    ├── __init__.py
    └── app.py           # Menu loop, I/O handlers
```

### 6. Error Handling Strategy

**Decision**: Custom exceptions for business errors, standard handling for I/O

**Rationale**:
- Clear distinction between user errors and system errors
- Enables consistent error messaging (FR-013)
- Business logic raises exceptions, CLI catches and formats
- No silent failures

**Exception Hierarchy**:
```python
class TodoError(Exception):
    """Base exception for todo app errors"""
    pass

class TaskNotFoundError(TodoError):
    """Raised when task ID doesn't exist"""
    pass

class ValidationError(TodoError):
    """Raised when input validation fails"""
    pass
```

### 7. Timestamp Handling

**Decision**: Use `datetime.datetime.now()` for Created At field

**Rationale**:
- Standard library, no dependencies
- Sufficient precision for display purposes
- UTC not required for single-user local app
- Format for display: ISO 8601 or human-readable

## Technology Decisions Summary

| Area | Decision | Constitution Alignment |
|------|----------|----------------------|
| Language | Python 3.11+ | IV. Technology Constraints |
| Storage | In-memory dict | Phase I constraint (no persistence) |
| Dependencies | Standard library only | Phase I constraint (no external deps) |
| Testing | pytest | IV. Development Tools |
| Linting | ruff | IV. Development Tools |
| Architecture | Models/Services/CLI layers | V. Clean Architecture |

## Risks and Mitigations

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| Data loss on exit | Certain | Low (Phase I design) | Warning message on exit (US-6) |
| ID overflow | Very Low | Low | Integer supports 2^63 tasks |
| Memory exhaustion | Very Low | Medium | 100 task target well within bounds |

## Open Questions

None. All technical decisions are resolved for Phase I scope.
