"""CLI application for the todo console.

This module provides the main entry point and menu-driven interface
for the todo application.
"""

from src.services.exceptions import TaskNotFoundError, ValidationError
from src.services.task_manager import TaskManager

# Error message constants (per contracts/cli-interface.md)
E001_INVALID_MENU = "Invalid input. Please enter a number between 1 and 7."
E002_INVALID_ID = "Invalid input. Please enter a number."
E003_NOT_FOUND = "Error: Task not found. Please enter a valid task ID."
E004_EMPTY_TITLE = "Task title cannot be empty"
E005_TRUNCATED = "Title truncated to 200 characters."


def _display_header() -> None:
    """Display the application header."""
    print("=" * 33)
    print("       TODO APPLICATION")
    print("         Phase I")
    print("=" * 33)
    print()


def _display_menu() -> None:
    """Display the main menu options."""
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task Complete")
    print("6. Mark Task Incomplete")
    print("7. Exit")
    print()


def _wait_for_continue() -> None:
    """Wait for user to press Enter to continue."""
    input("\nPress Enter to continue...")


def _get_task_id_input(prompt: str = "Enter task ID: ") -> int | None:
    """Get and validate task ID input from user.

    Args:
        prompt: The prompt to display.

    Returns:
        The task ID as integer, or None if input is invalid.
    """
    try:
        user_input = input(prompt).strip()
        return int(user_input)
    except ValueError:
        print(f"\n{E002_INVALID_ID}")
        return None


def _handle_add_task(manager: TaskManager) -> None:
    """Handle the Add Task menu option.

    Args:
        manager: The TaskManager instance.
    """
    print("\n--- Add New Task ---")
    title = input("Enter task title: ")

    try:
        task, truncated = manager.add_task(title)

        if truncated:
            print(f"\n{E005_TRUNCATED}")

        print("\nTask added successfully!")
        print(f"ID: {task.id}")
        print(f"Title: {task.title}")
        print(f"Status: {'Complete' if task.completed else 'Incomplete'}")
    except ValidationError:
        print(f"\n{E004_EMPTY_TITLE}")

    _wait_for_continue()


def _handle_view_tasks(manager: TaskManager) -> None:
    """Handle the View Tasks menu option.

    Args:
        manager: The TaskManager instance.
    """
    print("\n--- Your Tasks ---")

    tasks = manager.get_all_tasks()

    if not tasks:
        print("No tasks found. Add a task to get started.")
    else:
        # Display table header
        print(f"{'ID':<4}| {'Status':<11}| Title")
        print("-" * 4 + "|" + "-" * 12 + "|" + "-" * 27)

        # Display each task
        for task in tasks:
            status = "Complete" if task.completed else "Incomplete"
            print(f"{task.id:<4}| {status:<11}| {task.title}")

        # Display stats
        stats = manager.get_stats()
        print(f"\nTotal: {stats['total']} tasks ({stats['completed']} complete, "
              f"{stats['incomplete']} incomplete)")

    _wait_for_continue()


def _handle_update_task(manager: TaskManager) -> None:
    """Handle the Update Task menu option.

    Args:
        manager: The TaskManager instance.
    """
    print("\n--- Update Task ---")

    task_id = _get_task_id_input()
    if task_id is None:
        _wait_for_continue()
        return

    try:
        task = manager.get_task(task_id)
        print(f"Current title: {task.title}")
        new_title = input("Enter new title: ")

        task, truncated = manager.update_task(task_id, new_title)

        if truncated:
            print(f"\n{E005_TRUNCATED}")

        print("\nTask updated successfully!")
    except TaskNotFoundError:
        print(f"\n{E003_NOT_FOUND}")
    except ValidationError:
        print(f"\n{E004_EMPTY_TITLE}")

    _wait_for_continue()


def _handle_delete_task(manager: TaskManager) -> None:
    """Handle the Delete Task menu option.

    Args:
        manager: The TaskManager instance.
    """
    print("\n--- Delete Task ---")

    task_id = _get_task_id_input()
    if task_id is None:
        _wait_for_continue()
        return

    try:
        manager.delete_task(task_id)
        print("\nTask deleted successfully!")
    except TaskNotFoundError:
        print(f"\n{E003_NOT_FOUND}")

    _wait_for_continue()


def _handle_mark_complete(manager: TaskManager) -> None:
    """Handle the Mark Task Complete menu option.

    Args:
        manager: The TaskManager instance.
    """
    print("\n--- Mark Task Complete ---")

    task_id = _get_task_id_input()
    if task_id is None:
        _wait_for_continue()
        return

    try:
        manager.mark_complete(task_id)
        print("\nTask marked as complete!")
    except TaskNotFoundError:
        print(f"\n{E003_NOT_FOUND}")

    _wait_for_continue()


def _handle_mark_incomplete(manager: TaskManager) -> None:
    """Handle the Mark Task Incomplete menu option.

    Args:
        manager: The TaskManager instance.
    """
    print("\n--- Mark Task Incomplete ---")

    task_id = _get_task_id_input()
    if task_id is None:
        _wait_for_continue()
        return

    try:
        manager.mark_incomplete(task_id)
        print("\nTask marked as incomplete!")
    except TaskNotFoundError:
        print(f"\n{E003_NOT_FOUND}")

    _wait_for_continue()


def _handle_exit(manager: TaskManager) -> bool:
    """Handle the Exit menu option.

    Args:
        manager: The TaskManager instance.

    Returns:
        True to signal application should exit.
    """
    tasks = manager.get_all_tasks()
    if tasks:
        print("\nWARNING: All tasks will be lost (no persistence in Phase I).")

    print("\nThank you for using Todo Application!")
    print("Goodbye!")
    return True


def main() -> None:
    """Main entry point for the todo application."""
    manager = TaskManager()

    # Dispatch table for menu options
    handlers = {
        "1": lambda: _handle_add_task(manager),
        "2": lambda: _handle_view_tasks(manager),
        "3": lambda: _handle_update_task(manager),
        "4": lambda: _handle_delete_task(manager),
        "5": lambda: _handle_mark_complete(manager),
        "6": lambda: _handle_mark_incomplete(manager),
    }

    while True:
        _display_header()
        _display_menu()

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "7":
            if _handle_exit(manager):
                break
        elif choice in handlers:
            handlers[choice]()
        else:
            print(f"\n{E001_INVALID_MENU}")
            _wait_for_continue()


if __name__ == "__main__":
    main()
