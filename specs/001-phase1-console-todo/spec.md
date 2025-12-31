# Feature Specification: Phase I Console Todo Application

**Feature Branch**: `001-phase1-console-todo`
**Created**: 2025-12-29
**Status**: Draft
**Phase**: I (Foundation)
**Constitution Compliance**: Verified against Evolution of Todo Constitution v1.0.0

## Overview

Phase I delivers an in-memory Python console application for single-user task management. This is the foundational phase establishing core todo functionality without persistence, authentication, or external dependencies.

**Scope Boundaries**:
- IN: Console interface, in-memory storage, basic CRUD operations, task completion toggling
- OUT: File persistence, database, API, web interface, authentication, multi-user support

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Add a New Task (Priority: P1)

As a user, I want to add a new task to my todo list so that I can track work I need to complete.

**Why this priority**: Adding tasks is the most fundamental operation. Without the ability to create tasks, no other functionality has value. This is the entry point for all todo management.

**Independent Test**: Can be fully tested by launching the application, selecting "Add Task", entering a task title, and verifying the task appears in the list.

**Acceptance Scenarios**:

1. **Given** the application is running with an empty task list, **When** I select "Add Task" and enter "Buy groceries", **Then** a new task is created with title "Buy groceries", status "incomplete", and a unique ID is assigned.

2. **Given** the application is running with existing tasks, **When** I select "Add Task" and enter "Call dentist", **Then** the new task is added to the list without affecting existing tasks.

3. **Given** I am adding a task, **When** I enter an empty title (just whitespace or nothing), **Then** the system displays an error message "Task title cannot be empty" and prompts me to enter a valid title.

---

### User Story 2 - View Task List (Priority: P1)

As a user, I want to view all my tasks so that I can see what work needs to be done.

**Why this priority**: Viewing tasks is essential for users to understand their workload. This enables all other interactions by showing the current state.

**Independent Test**: Can be fully tested by adding tasks and then selecting "View Tasks" to see the complete list with IDs, titles, and completion status.

**Acceptance Scenarios**:

1. **Given** the application has tasks in memory, **When** I select "View Tasks", **Then** all tasks are displayed showing: ID, title, and completion status (complete/incomplete).

2. **Given** the application has no tasks, **When** I select "View Tasks", **Then** the system displays a message "No tasks found. Add a task to get started."

3. **Given** tasks exist with mixed completion status, **When** I view the task list, **Then** each task clearly indicates whether it is complete or incomplete.

---

### User Story 3 - Mark Task Complete/Incomplete (Priority: P2)

As a user, I want to mark tasks as complete or incomplete so that I can track my progress.

**Why this priority**: Completion tracking is the core value proposition of a todo app. Once tasks exist and can be viewed, users need to mark progress.

**Independent Test**: Can be fully tested by adding a task, marking it complete, viewing the list to confirm status change, then marking it incomplete again.

**Acceptance Scenarios**:

1. **Given** a task with ID "1" exists and is incomplete, **When** I select "Mark Complete" and enter ID "1", **Then** the task status changes to complete.

2. **Given** a task with ID "2" exists and is complete, **When** I select "Mark Incomplete" and enter ID "2", **Then** the task status changes to incomplete.

3. **Given** I try to toggle completion status, **When** I enter an ID that does not exist, **Then** the system displays "Task not found. Please enter a valid task ID."

---

### User Story 4 - Update Task Title (Priority: P3)

As a user, I want to update a task's title so that I can correct mistakes or refine task descriptions.

**Why this priority**: Editing is important but less critical than core CRUD. Users can delete and recreate tasks as a workaround.

**Independent Test**: Can be fully tested by adding a task, updating its title, and viewing the list to confirm the change.

**Acceptance Scenarios**:

1. **Given** a task with ID "1" and title "Buy grocries" exists, **When** I select "Update Task", enter ID "1", and provide new title "Buy groceries", **Then** the task title is updated to "Buy groceries".

2. **Given** I am updating a task, **When** I enter an ID that does not exist, **Then** the system displays "Task not found. Please enter a valid task ID."

3. **Given** I am updating a task, **When** I enter an empty new title, **Then** the system displays "Task title cannot be empty" and the original title is preserved.

---

### User Story 5 - Delete Task (Priority: P3)

As a user, I want to delete a task so that I can remove tasks that are no longer relevant.

**Why this priority**: Deletion is important for list management but is less frequently used than adding or completing tasks.

**Independent Test**: Can be fully tested by adding a task, deleting it by ID, and viewing the list to confirm removal.

**Acceptance Scenarios**:

1. **Given** a task with ID "1" exists, **When** I select "Delete Task" and enter ID "1", **Then** the task is removed from the list.

2. **Given** I try to delete a task, **When** I enter an ID that does not exist, **Then** the system displays "Task not found. Please enter a valid task ID."

3. **Given** a task is deleted, **When** I view the task list, **Then** the deleted task no longer appears.

---

### User Story 6 - Exit Application (Priority: P3)

As a user, I want to exit the application gracefully so that I can end my session.

**Why this priority**: Basic application lifecycle management. Required for a complete user experience.

**Independent Test**: Can be fully tested by selecting "Exit" and confirming the application terminates cleanly.

**Acceptance Scenarios**:

1. **Given** the application is running, **When** I select "Exit", **Then** the application displays a farewell message and terminates.

2. **Given** I have tasks in memory, **When** I exit the application, **Then** a warning message reminds me that tasks will be lost (no persistence in Phase I).

---

### Edge Cases

- **Empty task title**: System rejects empty or whitespace-only task titles with a clear error message.
- **Invalid task ID**: System handles non-existent IDs gracefully with "Task not found" message.
- **Non-numeric ID input**: System handles non-numeric input for ID fields with "Invalid input. Please enter a number."
- **Empty task list operations**: View, update, delete, and mark operations on empty list display appropriate "No tasks found" message.
- **Very long task title**: System accepts task titles up to 200 characters. Titles exceeding this limit are truncated with user notification.
- **Special characters in title**: System accepts special characters, numbers, and unicode in task titles.

## Requirements *(mandatory)*

### Functional Requirements

**Task Management**:
- **FR-001**: System MUST allow users to add new tasks with a text title.
- **FR-002**: System MUST assign a unique sequential integer ID to each task upon creation.
- **FR-003**: System MUST display all tasks with their ID, title, and completion status.
- **FR-004**: System MUST allow users to update the title of an existing task by ID.
- **FR-005**: System MUST allow users to delete a task by ID.
- **FR-006**: System MUST allow users to mark a task as complete by ID.
- **FR-007**: System MUST allow users to mark a task as incomplete by ID.

**Data Validation**:
- **FR-008**: System MUST reject empty or whitespace-only task titles.
- **FR-009**: System MUST validate that task IDs exist before performing update, delete, or completion toggle operations.
- **FR-010**: System MUST handle non-numeric input for ID fields gracefully.
- **FR-011**: System MUST limit task titles to 200 characters maximum.

**User Interface**:
- **FR-012**: System MUST present a menu-based interface with numbered options.
- **FR-013**: System MUST display clear error messages for invalid operations.
- **FR-014**: System MUST return to the main menu after each operation completes.
- **FR-015**: System MUST provide an option to exit the application.

**Data Storage**:
- **FR-016**: System MUST store all tasks in memory during runtime.
- **FR-017**: System MUST NOT persist data between application sessions (Phase I constraint).

### Key Entities

**Task**:
- Represents a single todo item that the user wants to track
- Attributes:
  - **ID**: Unique identifier (auto-generated sequential integer starting from 1)
  - **Title**: Text description of the task (1-200 characters, required)
  - **Completed**: Boolean status indicating whether the task is done (default: false)
  - **Created At**: Timestamp when the task was created (for display purposes)

**Task List**:
- Represents the collection of all tasks in memory
- Maintains task order by creation time
- Provides operations: add, get by ID, get all, update, delete

## CLI Interaction Flow

### Main Menu Structure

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

### Operation Flows

**Add Task Flow**:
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

**View Tasks Flow** (with tasks):
```
Enter your choice (1-7): 2

--- Your Tasks ---
ID  | Status     | Title
----|------------|---------------------------
1   | Incomplete | Buy groceries
2   | Complete   | Call dentist
3   | Incomplete | Finish report

Total: 3 tasks (1 complete, 2 incomplete)

Press Enter to continue...
```

**View Tasks Flow** (empty):
```
Enter your choice (1-7): 2

--- Your Tasks ---
No tasks found. Add a task to get started.

Press Enter to continue...
```

**Update Task Flow**:
```
Enter your choice (1-7): 3

--- Update Task ---
Enter task ID: 1
Current title: Buy grocries
Enter new title: Buy groceries

Task updated successfully!

Press Enter to continue...
```

**Delete Task Flow**:
```
Enter your choice (1-7): 4

--- Delete Task ---
Enter task ID: 1

Task deleted successfully!

Press Enter to continue...
```

**Mark Complete Flow**:
```
Enter your choice (1-7): 5

--- Mark Task Complete ---
Enter task ID: 1

Task marked as complete!

Press Enter to continue...
```

**Exit Flow**:
```
Enter your choice (1-7): 7

WARNING: All tasks will be lost (no persistence in Phase I).

Thank you for using Todo Application!
Goodbye!
```

**Error Handling Examples**:
```
Enter your choice (1-7): 3

--- Update Task ---
Enter task ID: 99

Error: Task not found. Please enter a valid task ID.

Press Enter to continue...
```

```
Enter your choice (1-7): abc

Invalid input. Please enter a number between 1 and 7.

Enter your choice (1-7): _
```

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can add a new task in under 10 seconds (from menu selection to confirmation).
- **SC-002**: Users can view their complete task list in under 2 seconds.
- **SC-003**: Users can mark a task complete/incomplete in under 5 seconds.
- **SC-004**: Users can update a task title in under 15 seconds.
- **SC-005**: Users can delete a task in under 5 seconds.
- **SC-006**: 100% of invalid inputs produce clear, actionable error messages.
- **SC-007**: Application handles up to 100 tasks without noticeable performance degradation.
- **SC-008**: All menu operations return to the main menu without crashes or hangs.
- **SC-009**: 90% of first-time users can complete all basic operations without documentation.

## Constraints

### Phase I Explicit Constraints

- **No databases**: All data is in-memory only
- **No file persistence**: Data is lost when application exits
- **No authentication**: Single implicit user
- **No web/API**: Console interface only
- **No advanced features**: No priorities, due dates, categories, or search
- **No multi-user**: Single user session only

### Technical Boundaries

- Python console application
- Standard library only (no external dependencies)
- Single-threaded execution
- Interactive terminal input/output

## Assumptions

- User has a terminal/console that supports standard input/output
- User can read English text
- User understands basic menu navigation (enter number, press Enter)
- Terminal window is at least 80 characters wide for proper display formatting
- IDs are integers starting from 1 and increment for each new task
- Deleted task IDs are not reused within a session

## Out of Scope (Phase I)

The following features are explicitly NOT part of Phase I and MUST NOT be implemented:

- Task priorities or importance levels
- Due dates or deadlines
- Task categories or tags
- Search or filter functionality
- Task sorting options
- Subtasks or task hierarchies
- Task notes or descriptions (beyond title)
- Data persistence (files, databases)
- Configuration files
- Command-line arguments
- Undo/redo functionality
- Bulk operations
- Data import/export
