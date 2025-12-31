"""Integration tests for the CLI application."""

from io import StringIO
from unittest.mock import patch

from src.cli.app import (
    E001_INVALID_MENU,
    E002_INVALID_ID,
    E003_NOT_FOUND,
    E004_EMPTY_TITLE,
    E005_TRUNCATED,
    _handle_add_task,
    _handle_delete_task,
    _handle_exit,
    _handle_mark_complete,
    _handle_mark_incomplete,
    _handle_update_task,
    _handle_view_tasks,
    main,
)
from src.models.task import MAX_TITLE_LENGTH
from src.services.task_manager import TaskManager


class TestAddTaskIntegration:
    """Integration tests for Add Task functionality (US1)."""

    def test_add_task_with_valid_title(self) -> None:
        """Add task with valid title should create task and show success."""
        manager = TaskManager()

        with patch("builtins.input", side_effect=["Buy groceries", ""]):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                _handle_add_task(manager)

        output = mock_stdout.getvalue()
        assert "Task added successfully!" in output
        assert "ID: 1" in output
        assert "Title: Buy groceries" in output
        assert "Status: Incomplete" in output

        # Verify task was created
        assert len(manager.get_all_tasks()) == 1
        assert manager.get_task(1).title == "Buy groceries"

    def test_add_task_with_empty_title(self) -> None:
        """Add task with empty title should show error."""
        manager = TaskManager()

        with patch("builtins.input", side_effect=["", ""]):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                _handle_add_task(manager)

        output = mock_stdout.getvalue()
        assert E004_EMPTY_TITLE in output

        # Verify no task was created
        assert len(manager.get_all_tasks()) == 0

    def test_add_task_with_long_title_shows_truncation_warning(self) -> None:
        """Add task with long title should show truncation warning."""
        manager = TaskManager()
        long_title = "x" * (MAX_TITLE_LENGTH + 50)

        with patch("builtins.input", side_effect=[long_title, ""]):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                _handle_add_task(manager)

        output = mock_stdout.getvalue()
        assert E005_TRUNCATED in output
        assert "Task added successfully!" in output

        # Verify task was created with truncated title
        task = manager.get_task(1)
        assert len(task.title) == MAX_TITLE_LENGTH


class TestViewTasksIntegration:
    """Integration tests for View Tasks functionality (US2)."""

    def test_view_empty_task_list(self) -> None:
        """View tasks on empty list should show 'No tasks found' message."""
        manager = TaskManager()

        with patch("builtins.input", return_value=""):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                _handle_view_tasks(manager)

        output = mock_stdout.getvalue()
        assert "No tasks found. Add a task to get started." in output

    def test_view_task_list_with_tasks(self) -> None:
        """View tasks should show formatted table with all tasks."""
        manager = TaskManager()
        manager.add_task("First task")
        manager.add_task("Second task")

        with patch("builtins.input", return_value=""):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                _handle_view_tasks(manager)

        output = mock_stdout.getvalue()
        assert "Your Tasks" in output
        assert "First task" in output
        assert "Second task" in output
        assert "Total: 2 tasks" in output

    def test_view_task_list_shows_completion_status(self) -> None:
        """View tasks should show correct completion status."""
        manager = TaskManager()
        task1, _ = manager.add_task("Incomplete task")
        task2, _ = manager.add_task("Complete task")
        manager.mark_complete(task2.id)

        with patch("builtins.input", return_value=""):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                _handle_view_tasks(manager)

        output = mock_stdout.getvalue()
        assert "Incomplete" in output
        assert "Complete" in output
        assert "1 complete" in output
        assert "1 incomplete" in output


class TestMarkCompleteIntegration:
    """Integration tests for Mark Complete functionality (US3)."""

    def test_mark_task_complete_success(self) -> None:
        """Mark incomplete task as complete should change status."""
        manager = TaskManager()
        task, _ = manager.add_task("Test task")

        with patch("builtins.input", side_effect=["1", ""]):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                _handle_mark_complete(manager)

        output = mock_stdout.getvalue()
        assert "Task marked as complete!" in output
        assert manager.get_task(1).completed is True

    def test_mark_complete_invalid_id(self) -> None:
        """Mark complete with non-existent ID should show error."""
        manager = TaskManager()

        with patch("builtins.input", side_effect=["99", ""]):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                _handle_mark_complete(manager)

        output = mock_stdout.getvalue()
        assert E003_NOT_FOUND in output

    def test_mark_complete_non_numeric_id(self) -> None:
        """Mark complete with non-numeric ID should show error."""
        manager = TaskManager()

        with patch("builtins.input", side_effect=["abc", ""]):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                _handle_mark_complete(manager)

        output = mock_stdout.getvalue()
        assert E002_INVALID_ID in output


class TestMarkIncompleteIntegration:
    """Integration tests for Mark Incomplete functionality (US3)."""

    def test_mark_task_incomplete_success(self) -> None:
        """Mark complete task as incomplete should change status."""
        manager = TaskManager()
        task, _ = manager.add_task("Test task")
        manager.mark_complete(task.id)

        with patch("builtins.input", side_effect=["1", ""]):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                _handle_mark_incomplete(manager)

        output = mock_stdout.getvalue()
        assert "Task marked as incomplete!" in output
        assert manager.get_task(1).completed is False

    def test_mark_incomplete_invalid_id(self) -> None:
        """Mark incomplete with non-existent ID should show error."""
        manager = TaskManager()

        with patch("builtins.input", side_effect=["99", ""]):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                _handle_mark_incomplete(manager)

        output = mock_stdout.getvalue()
        assert E003_NOT_FOUND in output


class TestUpdateTaskIntegration:
    """Integration tests for Update Task functionality (US4)."""

    def test_update_task_success(self) -> None:
        """Update task with valid new title should change title."""
        manager = TaskManager()
        manager.add_task("Original title")

        with patch("builtins.input", side_effect=["1", "Updated title", ""]):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                _handle_update_task(manager)

        output = mock_stdout.getvalue()
        assert "Task updated successfully!" in output
        assert manager.get_task(1).title == "Updated title"

    def test_update_task_invalid_id(self) -> None:
        """Update task with non-existent ID should show error."""
        manager = TaskManager()

        with patch("builtins.input", side_effect=["99", ""]):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                _handle_update_task(manager)

        output = mock_stdout.getvalue()
        assert E003_NOT_FOUND in output

    def test_update_task_empty_title(self) -> None:
        """Update task with empty title should show error and preserve original."""
        manager = TaskManager()
        manager.add_task("Original title")

        with patch("builtins.input", side_effect=["1", "", ""]):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                _handle_update_task(manager)

        output = mock_stdout.getvalue()
        assert E004_EMPTY_TITLE in output
        # Original should be preserved
        assert manager.get_task(1).title == "Original title"


class TestDeleteTaskIntegration:
    """Integration tests for Delete Task functionality (US5)."""

    def test_delete_task_success(self) -> None:
        """Delete existing task should remove it from list."""
        manager = TaskManager()
        manager.add_task("Task to delete")

        with patch("builtins.input", side_effect=["1", ""]):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                _handle_delete_task(manager)

        output = mock_stdout.getvalue()
        assert "Task deleted successfully!" in output
        assert len(manager.get_all_tasks()) == 0

    def test_delete_task_invalid_id(self) -> None:
        """Delete task with non-existent ID should show error."""
        manager = TaskManager()

        with patch("builtins.input", side_effect=["99", ""]):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                _handle_delete_task(manager)

        output = mock_stdout.getvalue()
        assert E003_NOT_FOUND in output

    def test_deleted_task_not_in_list(self) -> None:
        """Deleted task should not appear in task list."""
        manager = TaskManager()
        manager.add_task("Task 1")
        manager.add_task("Task 2")

        with patch("builtins.input", side_effect=["1", ""]):
            _handle_delete_task(manager)

        tasks = manager.get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0].title == "Task 2"


class TestExitIntegration:
    """Integration tests for Exit functionality (US6)."""

    def test_exit_with_no_tasks(self) -> None:
        """Exit with no tasks should show farewell without warning."""
        manager = TaskManager()

        with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
            result = _handle_exit(manager)

        output = mock_stdout.getvalue()
        assert result is True
        assert "Thank you for using Todo Application!" in output
        assert "Goodbye!" in output
        assert "WARNING" not in output

    def test_exit_with_tasks_shows_warning(self) -> None:
        """Exit with tasks should show data loss warning."""
        manager = TaskManager()
        manager.add_task("Test task")

        with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
            result = _handle_exit(manager)

        output = mock_stdout.getvalue()
        assert result is True
        assert "WARNING: All tasks will be lost" in output
        assert "Goodbye!" in output


class TestErrorHandlingIntegration:
    """Integration tests for error handling (Phase 9)."""

    def test_invalid_menu_choice_shows_error(self) -> None:
        """Invalid menu choice should show E001 error."""
        # Simulate: invalid choice, then exit
        with patch("builtins.input", side_effect=["8", "", "7"]):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                main()

        output = mock_stdout.getvalue()
        assert E001_INVALID_MENU in output

    def test_non_numeric_menu_choice_shows_error(self) -> None:
        """Non-numeric menu choice should show E001 error."""
        with patch("builtins.input", side_effect=["abc", "", "7"]):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                main()

        output = mock_stdout.getvalue()
        assert E001_INVALID_MENU in output


class TestMainLoopIntegration:
    """Integration tests for main application loop."""

    def test_main_loop_returns_to_menu_after_operation(self) -> None:
        """Main loop should return to menu after each operation."""
        # Add task, view tasks, then exit
        with patch("builtins.input", side_effect=[
            "1", "Test task", "",  # Add task
            "2", "",  # View tasks
            "7"  # Exit
        ]):
            with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
                main()

        output = mock_stdout.getvalue()
        # Menu should appear multiple times
        assert output.count("TODO APPLICATION") >= 2
        assert "Task added successfully!" in output
        assert "Test task" in output
        assert "Goodbye!" in output
