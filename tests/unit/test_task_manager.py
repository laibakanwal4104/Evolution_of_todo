"""Unit tests for the TaskManager service."""

import pytest

from src.models.task import MAX_TITLE_LENGTH
from src.services.exceptions import TaskNotFoundError, ValidationError
from src.services.task_manager import TaskManager


class TestTaskManagerAddTask:
    """Tests for TaskManager.add_task() method."""

    def test_add_task_creates_task_with_auto_increment_id(self) -> None:
        """add_task() should create tasks with sequential IDs starting from 1."""
        manager = TaskManager()

        task1, _ = manager.add_task("First task")
        task2, _ = manager.add_task("Second task")
        task3, _ = manager.add_task("Third task")

        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3

    def test_add_task_stores_task_in_collection(self) -> None:
        """add_task() should store the task in the internal collection."""
        manager = TaskManager()

        task, _ = manager.add_task("Test task")

        assert manager.get_task(task.id) == task

    def test_add_task_raises_for_empty_title(self) -> None:
        """add_task() should raise ValidationError for empty title."""
        manager = TaskManager()

        with pytest.raises(ValidationError, match="Task title cannot be empty"):
            manager.add_task("")

    def test_add_task_raises_for_whitespace_title(self) -> None:
        """add_task() should raise ValidationError for whitespace-only title."""
        manager = TaskManager()

        with pytest.raises(ValidationError, match="Task title cannot be empty"):
            manager.add_task("   ")

    def test_add_task_strips_whitespace(self) -> None:
        """add_task() should strip leading/trailing whitespace from title."""
        manager = TaskManager()

        task, _ = manager.add_task("  Test task  ")

        assert task.title == "Test task"

    def test_add_task_truncates_long_title(self) -> None:
        """add_task() should truncate titles exceeding MAX_TITLE_LENGTH."""
        manager = TaskManager()
        long_title = "x" * (MAX_TITLE_LENGTH + 50)

        task, truncated = manager.add_task(long_title)

        assert len(task.title) == MAX_TITLE_LENGTH
        assert truncated is True

    def test_add_task_returns_truncated_false_for_normal_title(self) -> None:
        """add_task() should return truncated=False for normal titles."""
        manager = TaskManager()

        task, truncated = manager.add_task("Normal title")

        assert truncated is False


class TestTaskManagerGetTask:
    """Tests for TaskManager.get_task() method."""

    def test_get_task_returns_correct_task(self) -> None:
        """get_task() should return the task with the given ID."""
        manager = TaskManager()
        task1, _ = manager.add_task("First")
        task2, _ = manager.add_task("Second")

        result = manager.get_task(2)

        assert result == task2

    def test_get_task_raises_for_nonexistent_id(self) -> None:
        """get_task() should raise TaskNotFoundError for invalid ID."""
        manager = TaskManager()
        manager.add_task("Test")

        with pytest.raises(TaskNotFoundError, match="Task with ID 99 not found"):
            manager.get_task(99)

    def test_get_task_raises_for_empty_collection(self) -> None:
        """get_task() should raise TaskNotFoundError when collection is empty."""
        manager = TaskManager()

        with pytest.raises(TaskNotFoundError):
            manager.get_task(1)


class TestTaskManagerGetAllTasks:
    """Tests for TaskManager.get_all_tasks() method."""

    def test_get_all_tasks_returns_all_tasks(self) -> None:
        """get_all_tasks() should return all tasks in the collection."""
        manager = TaskManager()
        manager.add_task("First")
        manager.add_task("Second")
        manager.add_task("Third")

        tasks = manager.get_all_tasks()

        assert len(tasks) == 3

    def test_get_all_tasks_returns_empty_list_when_empty(self) -> None:
        """get_all_tasks() should return empty list when no tasks exist."""
        manager = TaskManager()

        tasks = manager.get_all_tasks()

        assert tasks == []

    def test_get_all_tasks_preserves_order(self) -> None:
        """get_all_tasks() should return tasks in creation order."""
        manager = TaskManager()
        manager.add_task("First")
        manager.add_task("Second")
        manager.add_task("Third")

        tasks = manager.get_all_tasks()

        assert tasks[0].title == "First"
        assert tasks[1].title == "Second"
        assert tasks[2].title == "Third"


class TestTaskManagerUpdateTask:
    """Tests for TaskManager.update_task() method."""

    def test_update_task_changes_title(self) -> None:
        """update_task() should change the task's title."""
        manager = TaskManager()
        task, _ = manager.add_task("Original")

        updated, truncated = manager.update_task(task.id, "Updated")

        assert updated.title == "Updated"
        assert truncated is False

    def test_update_task_raises_for_nonexistent_id(self) -> None:
        """update_task() should raise TaskNotFoundError for invalid ID."""
        manager = TaskManager()

        with pytest.raises(TaskNotFoundError):
            manager.update_task(99, "New title")

    def test_update_task_raises_for_empty_title(self) -> None:
        """update_task() should raise ValidationError for empty title."""
        manager = TaskManager()
        task, _ = manager.add_task("Original")

        with pytest.raises(ValidationError, match="Task title cannot be empty"):
            manager.update_task(task.id, "")

        # Original title should be preserved
        assert task.title == "Original"


class TestTaskManagerDeleteTask:
    """Tests for TaskManager.delete_task() method."""

    def test_delete_task_removes_task(self) -> None:
        """delete_task() should remove the task from collection."""
        manager = TaskManager()
        task, _ = manager.add_task("Test")

        manager.delete_task(task.id)

        with pytest.raises(TaskNotFoundError):
            manager.get_task(task.id)

    def test_delete_task_raises_for_nonexistent_id(self) -> None:
        """delete_task() should raise TaskNotFoundError for invalid ID."""
        manager = TaskManager()

        with pytest.raises(TaskNotFoundError, match="Task with ID 99 not found"):
            manager.delete_task(99)

    def test_delete_task_does_not_affect_other_tasks(self) -> None:
        """delete_task() should not affect other tasks in collection."""
        manager = TaskManager()
        task1, _ = manager.add_task("First")
        task2, _ = manager.add_task("Second")
        task3, _ = manager.add_task("Third")

        manager.delete_task(task2.id)

        assert manager.get_task(task1.id).title == "First"
        assert manager.get_task(task3.id).title == "Third"
        assert len(manager.get_all_tasks()) == 2


class TestTaskManagerMarkComplete:
    """Tests for TaskManager.mark_complete() method."""

    def test_mark_complete_sets_completed_true(self) -> None:
        """mark_complete() should set task's completed to True."""
        manager = TaskManager()
        task, _ = manager.add_task("Test")

        result = manager.mark_complete(task.id)

        assert result.completed is True

    def test_mark_complete_raises_for_nonexistent_id(self) -> None:
        """mark_complete() should raise TaskNotFoundError for invalid ID."""
        manager = TaskManager()

        with pytest.raises(TaskNotFoundError):
            manager.mark_complete(99)


class TestTaskManagerMarkIncomplete:
    """Tests for TaskManager.mark_incomplete() method."""

    def test_mark_incomplete_sets_completed_false(self) -> None:
        """mark_incomplete() should set task's completed to False."""
        manager = TaskManager()
        task, _ = manager.add_task("Test")
        manager.mark_complete(task.id)

        result = manager.mark_incomplete(task.id)

        assert result.completed is False

    def test_mark_incomplete_raises_for_nonexistent_id(self) -> None:
        """mark_incomplete() should raise TaskNotFoundError for invalid ID."""
        manager = TaskManager()

        with pytest.raises(TaskNotFoundError):
            manager.mark_incomplete(99)


class TestTaskManagerGetStats:
    """Tests for TaskManager.get_stats() method."""

    def test_get_stats_returns_correct_counts(self) -> None:
        """get_stats() should return correct total, completed, incomplete counts."""
        manager = TaskManager()
        task1, _ = manager.add_task("Task 1")
        task2, _ = manager.add_task("Task 2")
        manager.add_task("Task 3")
        manager.mark_complete(task1.id)
        manager.mark_complete(task2.id)

        stats = manager.get_stats()

        assert stats["total"] == 3
        assert stats["completed"] == 2
        assert stats["incomplete"] == 1

    def test_get_stats_returns_zeros_when_empty(self) -> None:
        """get_stats() should return zeros when collection is empty."""
        manager = TaskManager()

        stats = manager.get_stats()

        assert stats["total"] == 0
        assert stats["completed"] == 0
        assert stats["incomplete"] == 0

    def test_get_stats_all_incomplete(self) -> None:
        """get_stats() should show all tasks as incomplete when none completed."""
        manager = TaskManager()
        manager.add_task("Task 1")
        manager.add_task("Task 2")

        stats = manager.get_stats()

        assert stats["total"] == 2
        assert stats["completed"] == 0
        assert stats["incomplete"] == 2

    def test_get_stats_all_complete(self) -> None:
        """get_stats() should show all tasks as complete when all completed."""
        manager = TaskManager()
        task1, _ = manager.add_task("Task 1")
        task2, _ = manager.add_task("Task 2")
        manager.mark_complete(task1.id)
        manager.mark_complete(task2.id)

        stats = manager.get_stats()

        assert stats["total"] == 2
        assert stats["completed"] == 2
        assert stats["incomplete"] == 0
