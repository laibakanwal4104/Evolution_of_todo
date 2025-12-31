# Implementation Plan: Phase I Console Todo Application

**Branch**: `001-phase1-console-todo` | **Date**: 2025-12-29 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-phase1-console-todo/spec.md`
**Constitution**: Evolution of Todo v1.0.0

## Summary

Phase I delivers an in-memory Python console application for single-user task management. The implementation follows a clean three-layer architecture (models, services, CLI) using only Python standard library. Tasks are stored in a dictionary with auto-incrementing integer IDs, exposed through an interactive menu-based interface supporting full CRUD operations and completion toggling.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: None (standard library only)
**Storage**: In-memory dictionary (no persistence)
**Testing**: pytest
**Target Platform**: Cross-platform console (Windows, macOS, Linux)
**Project Type**: Single project
**Performance Goals**: <2 seconds for any operation; supports 100+ tasks
**Constraints**: No external dependencies; no file I/O; no databases
**Scale/Scope**: Single user, ~100 tasks per session maximum

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Requirement | Status | Notes |
|-----------|-------------|--------|-------|
| I. Spec-Driven Development | Spec approved before plan | PASS | spec.md complete and validated |
| II. Agent Behavior Rules | No code without specs | PASS | Plan derived from spec only |
| III. Phase Governance | No future-phase features | PASS | Explicit Out of Scope section enforced |
| IV. Technology Constraints | Python 3.11+, pytest, ruff | PASS | Standard library only for Phase I |
| V. Quality Principles | Clean architecture, separation of concerns | PASS | Models/Services/CLI layers |
| VI. Test-First Development | Tests alongside implementation | PASS | Test structure defined |

**Gate Status**: PASSED - All constitution principles satisfied.

## Project Structure

### Documentation (this feature)

```text
specs/001-phase1-console-todo/
├── plan.md              # This file
├── spec.md              # Feature specification
├── research.md          # Phase 0 research decisions
├── data-model.md        # Entity definitions
├── quickstart.md        # User guide
├── contracts/
│   └── cli-interface.md # CLI contract definition
├── checklists/
│   └── requirements.md  # Spec validation checklist
└── tasks.md             # (Created by /sp.tasks - NOT this command)
```

### Source Code (repository root)

```text
src/
├── __init__.py
├── models/
│   ├── __init__.py
│   └── task.py              # Task dataclass
├── services/
│   ├── __init__.py
│   ├── task_manager.py      # TaskManager business logic
│   └── exceptions.py        # Custom exceptions
└── cli/
    ├── __init__.py
    └── app.py               # Main menu loop and handlers

tests/
├── __init__.py
├── unit/
│   ├── __init__.py
│   ├── test_task.py         # Task model tests
│   └── test_task_manager.py # TaskManager tests
└── integration/
    ├── __init__.py
    └── test_cli.py          # End-to-end CLI tests
```

**Structure Decision**: Single project structure selected. Clean separation into models (data), services (business logic), and cli (user interface) layers following Constitution Principle V.

## Architecture Design

### Layer Responsibilities

```
┌─────────────────────────────────────────────────────┐
│                    CLI Layer                         │
│  (src/cli/app.py)                                   │
│  - Display menus and prompts                        │
│  - Read user input                                  │
│  - Validate input format                            │
│  - Format and display output                        │
│  - Handle exceptions → user-friendly messages       │
└─────────────────────┬───────────────────────────────┘
                      │ calls
                      ▼
┌─────────────────────────────────────────────────────┐
│                 Service Layer                        │
│  (src/services/task_manager.py)                     │
│  - Business logic for task operations               │
│  - ID generation and management                     │
│  - Data validation (business rules)                 │
│  - Aggregate root for Task entities                 │
└─────────────────────┬───────────────────────────────┘
                      │ creates/manages
                      ▼
┌─────────────────────────────────────────────────────┐
│                  Model Layer                         │
│  (src/models/task.py)                               │
│  - Task dataclass definition                        │
│  - Field-level methods (mark_complete, etc.)        │
│  - Immutable fields (id, created_at)                │
└─────────────────────────────────────────────────────┘
```

### Data Flow

```
User Input
    │
    ▼
┌───────────┐    validate    ┌─────────────┐    execute    ┌──────┐
│ CLI Layer │ ──────────────>│ TaskManager │ ─────────────>│ Task │
└───────────┘                └─────────────┘               └──────┘
    │                              │                           │
    │                              │                           │
    ▼                              ▼                           ▼
Display Output              In-Memory Dict              Data Object
```

### Component Interactions

| Component | Depends On | Provides |
|-----------|------------|----------|
| Task (model) | Nothing | Data container with methods |
| TaskManager (service) | Task | CRUD operations, ID generation |
| CLI App | TaskManager | User interface, I/O handling |
| Exceptions | Nothing | Error types for flow control |

### Exception Handling Strategy

```python
# Hierarchy
TodoError (base)
├── TaskNotFoundError  # ID doesn't exist
└── ValidationError    # Invalid input data

# Flow
CLI catches all TodoError subclasses → friendly message
Unexpected exceptions → generic error + continue loop
```

## Key Implementation Decisions

### 1. Task Storage

**Decision**: `dict[int, Task]` in TaskManager
**Rationale**: O(1) lookup by ID; simple iteration for list view; native Python type

### 2. ID Generation

**Decision**: Auto-incrementing integer counter in TaskManager
**Rationale**: Human-readable; never reused (per spec); simple to implement

### 3. Menu Pattern

**Decision**: Dispatch table with infinite loop
**Rationale**: Clean separation of menu display and action handlers; easy to test

### 4. Input Validation

**Decision**: Two-layer validation
- CLI layer: Format validation (numeric, non-empty)
- Service layer: Business validation (ID exists, title constraints)

### 5. Timestamp Handling

**Decision**: `datetime.datetime.now()` on task creation
**Rationale**: Standard library; local time sufficient for single-user app

## Complexity Tracking

> **No violations requiring justification.** Plan adheres to all Constitution principles without deviation.

| Principle | Compliance | Notes |
|-----------|------------|-------|
| Clean Architecture | Full | Three distinct layers with unidirectional dependencies |
| Separation of Concerns | Full | Each module has single responsibility |
| No Over-engineering | Full | No patterns beyond immediate needs |

## Testing Strategy

### Test Coverage Targets

| Layer | Target | Rationale |
|-------|--------|-----------|
| Task model | 90%+ | Critical business entity |
| TaskManager | 90%+ | Core business logic |
| CLI | 80%+ | Integration testing more valuable |

### Test Categories

**Unit Tests** (`tests/unit/`):
- Task creation and methods
- TaskManager CRUD operations
- Exception raising conditions
- Edge cases (empty title, long title, invalid ID)

**Integration Tests** (`tests/integration/`):
- End-to-end menu flows
- Input/output verification
- Error message formatting

### Test Isolation

- TaskManager tests: Create fresh instance per test
- CLI tests: Mock input/output streams
- No shared state between tests

## File Inventory

| File | Purpose | Depends On |
|------|---------|------------|
| `src/models/task.py` | Task dataclass | Nothing |
| `src/services/exceptions.py` | Custom exceptions | Nothing |
| `src/services/task_manager.py` | Business logic | task.py, exceptions.py |
| `src/cli/app.py` | Main application | task_manager.py |
| `tests/unit/test_task.py` | Task tests | task.py |
| `tests/unit/test_task_manager.py` | Manager tests | task_manager.py |
| `tests/integration/test_cli.py` | CLI tests | app.py |
| `pyproject.toml` | Project config | N/A |

## Risk Assessment

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| Data loss on exit | Certain | Low | Warning message on exit (documented) |
| Input edge cases | Medium | Low | Comprehensive validation + tests |
| Test coverage gaps | Low | Medium | Coverage reporting in CI |

## Next Steps

After this plan is approved:
1. Run `/sp.tasks` to generate actionable task list
2. Implement in task order (models → services → CLI → tests)
3. Run `/sp.implement` to execute tasks

---

**Plan Status**: Complete
**Ready for**: `/sp.tasks`
