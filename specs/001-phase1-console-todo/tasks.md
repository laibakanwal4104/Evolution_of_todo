# Tasks: Phase I Console Todo Application

**Branch**: `001-phase1-console-todo`
**Date**: 2025-12-29
**Input**: Design documents from `/specs/001-phase1-console-todo/`
**Prerequisites**: plan.md, spec.md, data-model.md, contracts/cli-interface.md

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2)
- Include exact file paths in descriptions

## Traceability Matrix

| Task Range | Spec Reference | Plan Reference |
|------------|----------------|----------------|
| T001-T005 | - | Project Structure, File Inventory |
| T006-T009 | Key Entities, FR-016 | Data Model, Architecture Design |
| T010-T015 | US1, FR-001, FR-002, FR-008, FR-011 | CLI Layer, Service Layer |
| T016-T020 | US2, FR-003 | CLI Layer |
| T021-T025 | US3, FR-006, FR-007, FR-009 | Service Layer, CLI Layer |
| T026-T030 | US4, FR-004, FR-008, FR-009 | Service Layer, CLI Layer |
| T031-T034 | US5, FR-005, FR-009 | Service Layer, CLI Layer |
| T035-T038 | US6, FR-015, FR-017 | CLI Layer |
| T039-T044 | FR-010, FR-012, FR-013, FR-014 | Exception Handling, CLI Layer |
| T045-T052 | Testing Strategy | Test Categories |
| T053-T056 | - | Risk Assessment, Polish |

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure per plan.md

### T001 - Create project directory structure

**Description**: Create the directory structure as defined in plan.md Project Structure section.

**Preconditions**: Repository cloned, on branch `001-phase1-console-todo`

**Expected Output**: Directory tree created with all required folders

**Artifacts**:
```
src/
├── __init__.py
├── models/
│   └── __init__.py
├── services/
│   └── __init__.py
└── cli/
    └── __init__.py

tests/
├── __init__.py
├── unit/
│   └── __init__.py
└── integration/
    └── __init__.py
```

**Spec Reference**: plan.md → Project Structure → Source Code

- [X] T001 Create `src/` directory with `__init__.py`
- [X] T001a [P] Create `src/models/` directory with `__init__.py`
- [X] T001b [P] Create `src/services/` directory with `__init__.py`
- [X] T001c [P] Create `src/cli/` directory with `__init__.py`
- [X] T001d Create `tests/` directory with `__init__.py`
- [X] T001e [P] Create `tests/unit/` directory with `__init__.py`
- [X] T001f [P] Create `tests/integration/` directory with `__init__.py`

---

### T002 - Initialize Python project configuration

**Description**: Create `pyproject.toml` with project metadata and tool configuration.

**Preconditions**: T001 complete (directory structure exists)

**Expected Output**: `pyproject.toml` at repository root with:
- Project name: `todo-console`
- Python version: `>=3.11`
- Dependencies: None (standard library only)
- Dev dependencies: `pytest`, `pytest-cov`, `ruff`
- Tool configurations for pytest and ruff

**Artifacts**: `pyproject.toml`

**Spec Reference**: plan.md → Technical Context, Constitution → IV. Technology Constraints

- [X] T002 Create `pyproject.toml` with project metadata and tool configs

---

### T003 - Configure linting and formatting

**Description**: Configure ruff for linting and formatting per Constitution requirements.

**Preconditions**: T002 complete (pyproject.toml exists)

**Expected Output**: Ruff configuration in pyproject.toml with:
- Line length: 100
- Target Python version: 3.11
- Select rules: E, F, W, I (errors, pyflakes, warnings, isort)

**Artifacts**: Updated `pyproject.toml` (ruff section)

**Spec Reference**: Constitution → IV. Development Tools

- [X] T003 [P] Add ruff configuration to `pyproject.toml`

---

**Checkpoint**: Project structure and configuration complete. Ready for foundational code.

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

---

### T004 - Implement custom exceptions

**Description**: Create custom exception hierarchy for business logic errors as defined in data-model.md.

**Preconditions**: T001 complete (src/services/ directory exists)

**Expected Output**: Exception classes:
- `TodoError` (base)
- `TaskNotFoundError`
- `ValidationError`

**Artifacts**: `src/services/exceptions.py`

**Spec Reference**:
- data-model.md → Exceptions
- plan.md → Exception Handling Strategy

- [X] T004 Create `src/services/exceptions.py` with `TodoError`, `TaskNotFoundError`, `ValidationError`

---

### T005 - Implement Task dataclass

**Description**: Create Task entity as Python dataclass per data-model.md specification.

**Preconditions**: T004 complete (exceptions available for ValidationError)

**Expected Output**: Task dataclass with:
- Fields: id (int), title (str), completed (bool), created_at (datetime)
- Methods: `mark_complete()`, `mark_incomplete()`, `update_title()`
- Validation in `update_title()` for empty/long titles

**Artifacts**: `src/models/task.py`

**Spec Reference**:
- spec.md → Key Entities → Task
- data-model.md → Task entity
- FR-008, FR-011

- [X] T005 Create `src/models/task.py` with Task dataclass and methods

---

### T006 - Implement TaskManager service

**Description**: Create TaskManager as aggregate root for all task operations per data-model.md.

**Preconditions**: T004, T005 complete (exceptions and Task model available)

**Expected Output**: TaskManager class with:
- Internal storage: `_tasks: dict[int, Task]`
- ID counter: `_next_id: int`
- Methods: `add_task()`, `get_task()`, `get_all_tasks()`, `update_task()`, `delete_task()`, `mark_complete()`, `mark_incomplete()`, `get_stats()`
- Title validation helper: `_validate_title()`

**Artifacts**: `src/services/task_manager.py`

**Spec Reference**:
- data-model.md → TaskManager
- plan.md → Key Implementation Decisions
- FR-001 through FR-007, FR-016

- [X] T006 Create `src/services/task_manager.py` with TaskManager class

---

### T007 - Export models and services from package __init__.py

**Description**: Update package `__init__.py` files to export public classes.

**Preconditions**: T004, T005, T006 complete

**Expected Output**:
- `src/models/__init__.py` exports `Task`
- `src/services/__init__.py` exports `TaskManager`, `TodoError`, `TaskNotFoundError`, `ValidationError`

**Artifacts**:
- `src/models/__init__.py`
- `src/services/__init__.py`

- [X] T007a [P] Update `src/models/__init__.py` to export Task
- [X] T007b [P] Update `src/services/__init__.py` to export TaskManager and exceptions

---

### T008 - Unit tests for Task model

**Description**: Create unit tests for Task dataclass covering creation, methods, and validation.

**Preconditions**: T005 complete (Task model exists)

**Expected Output**: Test file with tests for:
- Task creation with valid data
- Task creation sets default values (completed=False, created_at)
- `mark_complete()` sets completed=True
- `mark_incomplete()` sets completed=False
- `update_title()` with valid title
- `update_title()` raises ValidationError for empty title
- `update_title()` truncates long titles to 200 chars

**Artifacts**: `tests/unit/test_task.py`

**Spec Reference**:
- plan.md → Testing Strategy
- Constitution → VI. Test-First Development

- [X] T008 Create `tests/unit/test_task.py` with Task model tests

---

### T009 - Unit tests for TaskManager service

**Description**: Create unit tests for TaskManager covering all CRUD operations and edge cases.

**Preconditions**: T006 complete (TaskManager exists)

**Expected Output**: Test file with tests for:
- `add_task()` creates task with auto-increment ID
- `add_task()` raises ValidationError for empty title
- `get_task()` returns correct task
- `get_task()` raises TaskNotFoundError for invalid ID
- `get_all_tasks()` returns all tasks
- `get_all_tasks()` returns empty list when no tasks
- `update_task()` changes title
- `update_task()` raises TaskNotFoundError for invalid ID
- `delete_task()` removes task
- `delete_task()` raises TaskNotFoundError for invalid ID
- `mark_complete()` sets completed=True
- `mark_incomplete()` sets completed=False
- `get_stats()` returns correct counts

**Artifacts**: `tests/unit/test_task_manager.py`

**Spec Reference**: plan.md → Testing Strategy

- [X] T009 Create `tests/unit/test_task_manager.py` with TaskManager tests

---

**Checkpoint**: Foundation ready - Models, services, exceptions, and their tests complete. User story CLI implementation can now begin.

---

## Phase 3: User Story 1 - Add a New Task (Priority: P1) 🎯 MVP

**Goal**: Users can add new tasks to the todo list via CLI menu

**Independent Test**: Launch app, select "1. Add Task", enter title, verify task created with success message

**Spec Reference**: spec.md → User Story 1, FR-001, FR-002, FR-008, FR-011

---

### T010 - Create CLI app skeleton with main menu

**Description**: Create the main CLI application with menu display and input loop.

**Preconditions**: T006, T007 complete (TaskManager available)

**Expected Output**: CLI app that:
- Displays menu header with application title
- Shows 7 menu options (per contracts/cli-interface.md)
- Reads user input
- Has dispatch table for routing to handlers
- Loops until exit selected

**Artifacts**: `src/cli/app.py`

**Spec Reference**:
- contracts/cli-interface.md → Main Menu
- plan.md → Key Implementation Decisions → Menu Pattern
- FR-012

- [X] T010 Create `src/cli/app.py` with main menu display and input loop

---

### T011 - Implement "Add Task" CLI handler

**Description**: Implement menu option 1 - Add Task functionality.

**Preconditions**: T010 complete (CLI app skeleton exists)

**Expected Output**: Handler that:
- Displays "--- Add New Task ---" header
- Prompts for task title
- Calls `TaskManager.add_task()`
- Displays success message with ID, title, status
- Handles ValidationError for empty titles
- Returns to main menu after "Press Enter to continue..."

**Artifacts**: Updated `src/cli/app.py`

**Spec Reference**:
- spec.md → User Story 1 → Acceptance Scenarios
- contracts/cli-interface.md → Add Task
- FR-001, FR-002, FR-008

- [X] T011 [US1] Implement `handle_add_task()` in `src/cli/app.py`

---

### T012 - Implement title length truncation with warning

**Description**: Add handling for titles exceeding 200 characters per FR-011.

**Preconditions**: T011 complete

**Expected Output**:
- Titles > 200 chars are truncated
- User sees warning message about truncation
- Task is still created successfully

**Artifacts**: Updated `src/cli/app.py`

**Spec Reference**:
- spec.md → Edge Cases → Very long task title
- FR-011

- [X] T012 [US1] Add title truncation warning to `handle_add_task()`

---

### T013 - Integration test for Add Task flow

**Description**: Create integration test for complete Add Task user journey.

**Preconditions**: T011, T012 complete

**Expected Output**: Test that:
- Simulates user selecting "1" from menu
- Provides task title input
- Verifies success message output
- Verifies task appears in manager's task list

**Artifacts**: `tests/integration/test_cli.py` (Add Task section)

**Spec Reference**: spec.md → User Story 1 → Independent Test

- [X] T013 [US1] Add integration test for Add Task in `tests/integration/test_cli.py`

---

**Checkpoint**: User Story 1 (Add Task) complete and testable independently.

---

## Phase 4: User Story 2 - View Task List (Priority: P1)

**Goal**: Users can view all tasks with ID, title, and completion status

**Independent Test**: Add tasks, select "2. View Tasks", verify list displays correctly

**Spec Reference**: spec.md → User Story 2, FR-003

---

### T014 - Implement "View Tasks" CLI handler

**Description**: Implement menu option 2 - View Tasks functionality.

**Preconditions**: T010 complete (CLI app skeleton exists)

**Expected Output**: Handler that:
- Displays "--- Your Tasks ---" header
- If no tasks: shows "No tasks found. Add a task to get started."
- If tasks exist: displays table with ID, Status, Title columns
- Shows total count with complete/incomplete breakdown
- Returns to main menu after "Press Enter to continue..."

**Artifacts**: Updated `src/cli/app.py`

**Spec Reference**:
- spec.md → User Story 2 → Acceptance Scenarios
- contracts/cli-interface.md → View Tasks
- FR-003

- [X] T014 [US2] Implement `handle_view_tasks()` in `src/cli/app.py`

---

### T015 - Implement task list table formatting

**Description**: Create formatted table output for task list display.

**Preconditions**: T014 complete

**Expected Output**:
- ID column: 3 chars, left-aligned
- Status column: 10 chars ("Complete" or "Incomplete")
- Title column: remaining width
- Header row with separators
- Proper alignment for all rows

**Artifacts**: Updated `src/cli/app.py` (formatting helper)

**Spec Reference**: contracts/cli-interface.md → View Tasks → Formatting Rules

- [X] T015 [US2] Add task list table formatting to `handle_view_tasks()`

---

### T016 - Integration test for View Tasks flow

**Description**: Create integration tests for View Tasks scenarios.

**Preconditions**: T014, T015 complete

**Expected Output**: Tests for:
- View empty task list → shows "No tasks found" message
- View list with tasks → shows formatted table
- View list with mixed completion status → shows correct status labels

**Artifacts**: Updated `tests/integration/test_cli.py` (View Tasks section)

**Spec Reference**: spec.md → User Story 2 → Acceptance Scenarios

- [X] T016 [US2] Add integration tests for View Tasks in `tests/integration/test_cli.py`

---

**Checkpoint**: User Stories 1 & 2 complete. Users can add and view tasks.

---

## Phase 5: User Story 3 - Mark Task Complete/Incomplete (Priority: P2)

**Goal**: Users can toggle task completion status by ID

**Independent Test**: Add task, mark complete, verify status changes to Complete

**Spec Reference**: spec.md → User Story 3, FR-006, FR-007, FR-009

---

### T017 - Implement "Mark Task Complete" CLI handler

**Description**: Implement menu option 5 - Mark Task Complete functionality.

**Preconditions**: T010 complete, TaskManager has mark_complete()

**Expected Output**: Handler that:
- Displays "--- Mark Task Complete ---" header
- Prompts for task ID
- Validates numeric input
- Calls `TaskManager.mark_complete()`
- Displays success message
- Handles TaskNotFoundError with "Task not found" message
- Returns to main menu

**Artifacts**: Updated `src/cli/app.py`

**Spec Reference**:
- spec.md → User Story 3 → Acceptance Scenarios
- contracts/cli-interface.md → Mark Complete
- FR-006, FR-009

- [X] T017 [US3] Implement `handle_mark_complete()` in `src/cli/app.py`

---

### T018 - Implement "Mark Task Incomplete" CLI handler

**Description**: Implement menu option 6 - Mark Task Incomplete functionality.

**Preconditions**: T010 complete, TaskManager has mark_incomplete()

**Expected Output**: Handler that:
- Displays "--- Mark Task Incomplete ---" header
- Prompts for task ID
- Validates numeric input
- Calls `TaskManager.mark_incomplete()`
- Displays success message
- Handles TaskNotFoundError with "Task not found" message
- Returns to main menu

**Artifacts**: Updated `src/cli/app.py`

**Spec Reference**:
- spec.md → User Story 3 → Acceptance Scenarios
- contracts/cli-interface.md → Mark Incomplete
- FR-007, FR-009

- [X] T018 [US3] Implement `handle_mark_incomplete()` in `src/cli/app.py`

---

### T019 - Create shared ID input helper

**Description**: Extract common ID input/validation logic into reusable helper.

**Preconditions**: T017, T018 complete (patterns identified)

**Expected Output**: Helper function that:
- Prompts for task ID
- Validates input is numeric
- Returns integer ID or raises appropriate error
- Reusable by mark complete, mark incomplete, update, delete handlers

**Artifacts**: Updated `src/cli/app.py` (helper function)

**Spec Reference**:
- FR-010 (non-numeric handling)
- plan.md → Input Validation → CLI layer

- [X] T019 [US3] Create `_get_task_id_input()` helper in `src/cli/app.py`

---

### T020 - Integration tests for Mark Complete/Incomplete flows

**Description**: Create integration tests for completion toggling.

**Preconditions**: T017, T018 complete

**Expected Output**: Tests for:
- Mark incomplete task as complete → status changes
- Mark complete task as incomplete → status changes
- Mark with invalid ID → shows error message
- Mark with non-numeric ID → shows input error

**Artifacts**: Updated `tests/integration/test_cli.py` (Mark Complete/Incomplete section)

**Spec Reference**: spec.md → User Story 3 → Acceptance Scenarios

- [X] T020 [US3] Add integration tests for Mark Complete/Incomplete in `tests/integration/test_cli.py`

---

**Checkpoint**: User Story 3 complete. Users can toggle task completion status.

---

## Phase 6: User Story 4 - Update Task Title (Priority: P3)

**Goal**: Users can edit task titles by ID

**Independent Test**: Add task, update title, verify title changes

**Spec Reference**: spec.md → User Story 4, FR-004, FR-008, FR-009

---

### T021 - Implement "Update Task" CLI handler

**Description**: Implement menu option 3 - Update Task functionality.

**Preconditions**: T019 complete (ID input helper available)

**Expected Output**: Handler that:
- Displays "--- Update Task ---" header
- Prompts for task ID (using helper)
- Shows current title
- Prompts for new title
- Calls `TaskManager.update_task()`
- Displays success message
- Handles TaskNotFoundError and ValidationError
- Returns to main menu

**Artifacts**: Updated `src/cli/app.py`

**Spec Reference**:
- spec.md → User Story 4 → Acceptance Scenarios
- contracts/cli-interface.md → Update Task
- FR-004, FR-008, FR-009

- [X] T021 [US4] Implement `handle_update_task()` in `src/cli/app.py`

---

### T022 - Integration tests for Update Task flow

**Description**: Create integration tests for Update Task scenarios.

**Preconditions**: T021 complete

**Expected Output**: Tests for:
- Update task with valid new title → title changes
- Update with invalid ID → shows error message
- Update with empty new title → shows validation error, original preserved

**Artifacts**: Updated `tests/integration/test_cli.py` (Update Task section)

**Spec Reference**: spec.md → User Story 4 → Acceptance Scenarios

- [X] T022 [US4] Add integration tests for Update Task in `tests/integration/test_cli.py`

---

**Checkpoint**: User Story 4 complete. Users can update task titles.

---

## Phase 7: User Story 5 - Delete Task (Priority: P3)

**Goal**: Users can delete tasks by ID

**Independent Test**: Add task, delete by ID, verify task no longer in list

**Spec Reference**: spec.md → User Story 5, FR-005, FR-009

---

### T023 - Implement "Delete Task" CLI handler

**Description**: Implement menu option 4 - Delete Task functionality.

**Preconditions**: T019 complete (ID input helper available)

**Expected Output**: Handler that:
- Displays "--- Delete Task ---" header
- Prompts for task ID (using helper)
- Calls `TaskManager.delete_task()`
- Displays "Task deleted successfully!" message
- Handles TaskNotFoundError with "Task not found" message
- Returns to main menu

**Artifacts**: Updated `src/cli/app.py`

**Spec Reference**:
- spec.md → User Story 5 → Acceptance Scenarios
- contracts/cli-interface.md → Delete Task
- FR-005, FR-009

- [X] T023 [US5] Implement `handle_delete_task()` in `src/cli/app.py`

---

### T024 - Integration tests for Delete Task flow

**Description**: Create integration tests for Delete Task scenarios.

**Preconditions**: T023 complete

**Expected Output**: Tests for:
- Delete existing task → task removed, success message
- Delete with invalid ID → shows error message
- Verify deleted task not in list

**Artifacts**: Updated `tests/integration/test_cli.py` (Delete Task section)

**Spec Reference**: spec.md → User Story 5 → Acceptance Scenarios

- [X] T024 [US5] Add integration tests for Delete Task in `tests/integration/test_cli.py`

---

**Checkpoint**: User Story 5 complete. Users can delete tasks.

---

## Phase 8: User Story 6 - Exit Application (Priority: P3)

**Goal**: Users can exit the application gracefully with data loss warning

**Independent Test**: Select Exit, verify warning message and clean termination

**Spec Reference**: spec.md → User Story 6, FR-015, FR-017

---

### T025 - Implement "Exit" CLI handler

**Description**: Implement menu option 7 - Exit functionality.

**Preconditions**: T010 complete (menu loop exists)

**Expected Output**: Handler that:
- Displays warning about data loss (Phase I has no persistence)
- Displays farewell message
- Terminates application cleanly (exit code 0)

**Artifacts**: Updated `src/cli/app.py`

**Spec Reference**:
- spec.md → User Story 6 → Acceptance Scenarios
- contracts/cli-interface.md → Exit
- FR-015, FR-017

- [X] T025 [US6] Implement `handle_exit()` in `src/cli/app.py`

---

### T026 - Integration test for Exit flow

**Description**: Create integration test for Exit functionality.

**Preconditions**: T025 complete

**Expected Output**: Test that:
- Verifies warning message displayed
- Verifies farewell message displayed
- Verifies application terminates

**Artifacts**: Updated `tests/integration/test_cli.py` (Exit section)

**Spec Reference**: spec.md → User Story 6 → Acceptance Scenarios

- [X] T026 [US6] Add integration test for Exit in `tests/integration/test_cli.py`

---

**Checkpoint**: User Story 6 complete. Application has complete lifecycle.

---

## Phase 9: Input Validation & Error Handling

**Purpose**: Ensure robust handling of all edge cases and invalid inputs

**Spec Reference**: spec.md → Edge Cases, FR-010, FR-013

---

### T027 - Implement menu choice validation

**Description**: Add validation for main menu input (must be 1-7).

**Preconditions**: T010 complete

**Expected Output**:
- Non-numeric input shows "Invalid input. Please enter a number between 1 and 7."
- Out-of-range numbers show same error
- Loop continues after error (doesn't crash)

**Artifacts**: Updated `src/cli/app.py`

**Spec Reference**:
- contracts/cli-interface.md → Menu Contract → Invalid Input Response
- FR-010, FR-013

- [X] T027 Add menu choice validation to main loop in `src/cli/app.py`

---

### T028 - Implement "Press Enter to continue" helper

**Description**: Create consistent helper for pausing after each operation.

**Preconditions**: All handlers started

**Expected Output**: Helper function that:
- Displays "Press Enter to continue..."
- Waits for Enter key
- Clears/returns to menu

**Artifacts**: Updated `src/cli/app.py`

**Spec Reference**: contracts/cli-interface.md → All Operation Flows

- [X] T028 Create `_wait_for_continue()` helper in `src/cli/app.py`

---

### T029 - Add error message consistency

**Description**: Ensure all error messages match the Error Message Catalog in contracts.

**Preconditions**: All handlers complete

**Expected Output**: All error messages match exactly:
- E001: "Invalid input. Please enter a number between 1 and 7."
- E002: "Invalid input. Please enter a number."
- E003: "Error: Task not found. Please enter a valid task ID."
- E004: "Task title cannot be empty"
- E005: "Title truncated to 200 characters."

**Artifacts**: Updated `src/cli/app.py`

**Spec Reference**: contracts/cli-interface.md → Error Message Catalog

- [X] T029 Verify all error messages match catalog in `src/cli/app.py`

---

### T030 - Integration tests for error handling

**Description**: Create tests for all error scenarios in Error Message Catalog.

**Preconditions**: T027, T028, T029 complete

**Expected Output**: Tests verifying each error message is displayed correctly for its trigger condition

**Artifacts**: Updated `tests/integration/test_cli.py` (Error Handling section)

**Spec Reference**: contracts/cli-interface.md → Error Message Catalog

- [X] T030 Add error handling integration tests in `tests/integration/test_cli.py`

---

**Checkpoint**: All error handling complete. Application handles all edge cases gracefully.

---

## Phase 10: Polish & Final Validation

**Purpose**: Final quality assurance and documentation validation

---

### T031 - Export CLI app entry point

**Description**: Update package exports and ensure app can be run as module.

**Preconditions**: All implementation complete

**Expected Output**:
- `src/cli/__init__.py` exports main entry point
- `src/__init__.py` has proper exports
- Can run via `python -m src.cli.app`

**Artifacts**:
- `src/__init__.py`
- `src/cli/__init__.py`

- [X] T031 Update package `__init__.py` files for proper exports

---

### T032 - Add module docstrings

**Description**: Add module-level docstrings to all Python files.

**Preconditions**: All implementation complete

**Expected Output**: Each `.py` file has docstring describing its purpose

**Artifacts**: All `src/**/*.py` files

- [X] T032 [P] Add docstrings to all source files

---

### T033 - Run full test suite and verify coverage

**Description**: Execute all tests and verify coverage targets met.

**Preconditions**: All tests written

**Expected Output**:
- All tests pass
- Task model: ≥90% coverage
- TaskManager: ≥90% coverage
- CLI: ≥80% coverage

**Artifacts**: Test output, coverage report

**Spec Reference**: plan.md → Testing Strategy → Test Coverage Targets

- [X] T033 Run `pytest --cov=src --cov-report=term-missing` and verify targets

---

### T034 - Validate quickstart.md instructions

**Description**: Follow quickstart.md instructions to verify accuracy.

**Preconditions**: All implementation complete

**Expected Output**:
- Application launches correctly
- All documented commands work as described
- Output matches examples in quickstart.md

**Artifacts**: None (validation only)

**Spec Reference**: specs/001-phase1-console-todo/quickstart.md

- [X] T034 Manually test all quickstart.md instructions

---

### T035 - Run linting and fix issues

**Description**: Run ruff and fix any linting issues.

**Preconditions**: All code complete

**Expected Output**: `ruff check src/ tests/` passes with no errors

**Artifacts**: Any fixed source files

**Spec Reference**: Constitution → IV. Development Tools

- [X] T035 Run `ruff check src/ tests/` and fix issues

---

### T036 - Final acceptance testing

**Description**: Perform end-to-end testing of all acceptance scenarios from spec.md.

**Preconditions**: T033, T034, T035 complete

**Expected Output**: All acceptance scenarios from spec.md pass:
- US1: Add Task (3 scenarios)
- US2: View Tasks (3 scenarios)
- US3: Mark Complete/Incomplete (3 scenarios)
- US4: Update Task (3 scenarios)
- US5: Delete Task (3 scenarios)
- US6: Exit (2 scenarios)
- All edge cases handled

**Artifacts**: None (validation only)

**Spec Reference**: spec.md → All User Stories → Acceptance Scenarios

- [X] T036 Execute all acceptance scenarios from spec.md

---

**Checkpoint**: Phase I implementation complete. All user stories functional, all tests passing, all documentation accurate.

---

## Dependencies & Execution Order

### Phase Dependencies

```
Phase 1 (Setup) ──────────────────────────────────────┐
                                                       │
Phase 2 (Foundation) ◄────────────────────────────────┘
    │
    │ BLOCKS all user stories until complete
    │
    ├───► Phase 3 (US1: Add Task) ─────────────────────┐
    │                                                   │
    ├───► Phase 4 (US2: View Tasks) ◄──────────────────┤
    │                                                   │
    ├───► Phase 5 (US3: Mark Complete) ◄───────────────┤
    │                                                   │
    ├───► Phase 6 (US4: Update Task) ◄─────────────────┤
    │                                                   │
    ├───► Phase 7 (US5: Delete Task) ◄─────────────────┤
    │                                                   │
    └───► Phase 8 (US6: Exit) ◄────────────────────────┤
                                                        │
Phase 9 (Error Handling) ◄─────────────────────────────┤
                                                        │
Phase 10 (Polish) ◄────────────────────────────────────┘
```

### Critical Path

1. T001 → T002 → T004 → T005 → T006 → T007 (Foundation)
2. T010 (CLI skeleton - enables all handlers)
3. User stories can proceed in priority order: US1 → US2 → US3 → US4 → US5 → US6
4. Error handling (Phase 9) after all handlers complete
5. Polish (Phase 10) last

### Parallel Opportunities

| Phase | Parallel Tasks |
|-------|----------------|
| Phase 1 | T001a-f, T003 |
| Phase 2 | T007a-b, T008-T009 (after T005-T006) |
| Phase 10 | T032 |

---

## Task Summary

| Phase | Tasks | Purpose |
|-------|-------|---------|
| 1: Setup | T001-T003 | Project structure and config |
| 2: Foundation | T004-T009 | Models, services, exceptions, unit tests |
| 3: US1 Add | T010-T013 | Add task functionality |
| 4: US2 View | T014-T016 | View tasks functionality |
| 5: US3 Mark | T017-T020 | Mark complete/incomplete |
| 6: US4 Update | T021-T022 | Update task title |
| 7: US5 Delete | T023-T024 | Delete task |
| 8: US6 Exit | T025-T026 | Exit application |
| 9: Errors | T027-T030 | Input validation and error handling |
| 10: Polish | T031-T036 | Final quality assurance |

**Total Tasks**: 36 tasks (with sub-tasks: ~45 items)

---

## Notes

- [P] tasks can run in parallel (different files, no dependencies)
- [US#] labels map tasks to specific user stories for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate incrementally
- All tasks derived from spec.md, plan.md, and data-model.md - NO new features introduced
