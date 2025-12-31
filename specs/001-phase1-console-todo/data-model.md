# Data Model: Phase I Console Todo Application

**Branch**: `001-phase1-console-todo`
**Date**: 2025-12-29
**Derived From**: spec.md Key Entities section

## Entities

### Task

Represents a single todo item that the user wants to track.

**Attributes**:

| Field | Type | Constraints | Default | Description |
|-------|------|-------------|---------|-------------|
| id | int | Required, unique, positive, immutable | Auto-generated | Sequential identifier starting from 1 |
| title | str | Required, 1-200 characters, non-whitespace | None | Text description of the task |
| completed | bool | Required | False | Whether the task has been completed |
| created_at | datetime | Required, immutable | Current timestamp | When the task was created |

**Validation Rules**:
- `id`: Must be a positive integer; auto-assigned on creation; never reused within session
- `title`: Must not be empty or whitespace-only; maximum 200 characters; truncation with warning if exceeded
- `completed`: Boolean only; no other states
- `created_at`: Set once on creation; never modified

**State Transitions**:

```
[Created] --> completed=False (initial state)
     |
     v
[Incomplete] <--> [Complete]
     |                |
     v                v
[Deleted]        [Deleted]
```

- Task starts as incomplete (completed=False)
- Can transition between incomplete and complete any number of times
- Can be deleted from any state
- Deletion is permanent (no soft delete in Phase I)

**Python Implementation**:

```python
from dataclasses import dataclass, field
from datetime import datetime

@dataclass
class Task:
    id: int
    title: str
    completed: bool = False
    created_at: datetime = field(default_factory=datetime.now)

    def mark_complete(self) -> None:
        self.completed = True

    def mark_incomplete(self) -> None:
        self.completed = False

    def update_title(self, new_title: str) -> None:
        if not new_title or not new_title.strip():
            raise ValidationError("Task title cannot be empty")
        if len(new_title) > 200:
            new_title = new_title[:200]  # Truncate with warning handled by caller
        self.title = new_title.strip()
```

### TaskManager (Aggregate)

Represents the collection of all tasks in memory. Acts as the aggregate root for task operations.

**Responsibilities**:
- Maintain task collection
- Generate unique IDs
- Provide CRUD operations
- Enforce business rules

**Attributes**:

| Field | Type | Description |
|-------|------|-------------|
| _tasks | dict[int, Task] | Internal storage mapping ID to Task |
| _next_id | int | Counter for ID generation |

**Operations**:

| Operation | Input | Output | Errors |
|-----------|-------|--------|--------|
| add_task | title: str | Task | ValidationError if title empty |
| get_task | id: int | Task | TaskNotFoundError if not exists |
| get_all_tasks | None | list[Task] | None (empty list if none) |
| update_task | id: int, title: str | Task | TaskNotFoundError, ValidationError |
| delete_task | id: int | None | TaskNotFoundError if not exists |
| mark_complete | id: int | Task | TaskNotFoundError if not exists |
| mark_incomplete | id: int | Task | TaskNotFoundError if not exists |
| get_stats | None | dict | Returns count stats |

**Python Implementation**:

```python
class TaskManager:
    def __init__(self):
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def add_task(self, title: str) -> Task:
        validated_title = self._validate_title(title)
        task = Task(id=self._next_id, title=validated_title)
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task

    def get_task(self, task_id: int) -> Task:
        if task_id not in self._tasks:
            raise TaskNotFoundError(f"Task with ID {task_id} not found")
        return self._tasks[task_id]

    def get_all_tasks(self) -> list[Task]:
        return list(self._tasks.values())

    def update_task(self, task_id: int, new_title: str) -> Task:
        task = self.get_task(task_id)
        task.update_title(new_title)
        return task

    def delete_task(self, task_id: int) -> None:
        if task_id not in self._tasks:
            raise TaskNotFoundError(f"Task with ID {task_id} not found")
        del self._tasks[task_id]

    def mark_complete(self, task_id: int) -> Task:
        task = self.get_task(task_id)
        task.mark_complete()
        return task

    def mark_incomplete(self, task_id: int) -> Task:
        task = self.get_task(task_id)
        task.mark_incomplete()
        return task

    def get_stats(self) -> dict:
        total = len(self._tasks)
        completed = sum(1 for t in self._tasks.values() if t.completed)
        return {
            "total": total,
            "completed": completed,
            "incomplete": total - completed
        }

    def _validate_title(self, title: str) -> str:
        if not title or not title.strip():
            raise ValidationError("Task title cannot be empty")
        title = title.strip()
        if len(title) > 200:
            title = title[:200]
        return title
```

## Exceptions

Custom exceptions for business logic errors:

```python
class TodoError(Exception):
    """Base exception for todo application errors"""
    pass

class TaskNotFoundError(TodoError):
    """Raised when a task ID does not exist"""
    pass

class ValidationError(TodoError):
    """Raised when input validation fails"""
    pass
```

## Data Flow

```
User Input (CLI)
       |
       v
+-------------+     +---------------+     +------+
| CLI Handler | --> | TaskManager   | --> | Task |
+-------------+     +---------------+     +------+
       |                   |
       v                   v
  Display Output    In-Memory Dict
```

1. User provides input via CLI
2. CLI handler validates input format (numeric ID, non-empty string)
3. CLI calls appropriate TaskManager method
4. TaskManager applies business rules and updates data
5. TaskManager returns result or raises exception
6. CLI formats and displays result to user

## Relationships

```
TaskManager 1 -------- * Task
     |                    |
     | manages            | belongs to
     | generates IDs      | has unique ID
     | enforces rules     | holds data
```

- TaskManager is the single owner of all Task instances
- Tasks do not reference each other (no relationships between tasks in Phase I)
- No external references (no user entity, no category entity in Phase I)
