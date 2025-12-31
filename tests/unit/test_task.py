"""Unit tests for the Task model."""

from datetime import datetime

import pytest

from src.models.task import MAX_TITLE_LENGTH, Task
from src.services.exceptions import ValidationError


class TestTaskCreation:
    """Tests for Task creation and default values."""

    def test_create_task_with_valid_data(self) -> None:
        """Task should be created with provided id and title."""
        task = Task(id=1, title="Buy groceries")

        assert task.id == 1
        assert task.title == "Buy groceries"

    def test_task_defaults_to_incomplete(self) -> None:
        """New task should have completed=False by default."""
        task = Task(id=1, title="Test task")

        assert task.completed is False

    def test_task_sets_created_at_timestamp(self) -> None:
        """New task should have created_at timestamp set."""
        before = datetime.now()
        task = Task(id=1, title="Test task")
        after = datetime.now()

        assert task.created_at >= before
        assert task.created_at <= after

    def test_create_task_with_special_characters(self) -> None:
        """Task should accept special characters in title."""
        task = Task(id=1, title="Buy groceries! @#$%^&*()")

        assert task.title == "Buy groceries! @#$%^&*()"

    def test_create_task_with_unicode(self) -> None:
        """Task should accept unicode characters in title."""
        task = Task(id=1, title="Comprar víveres 购物")

        assert task.title == "Comprar víveres 购物"


class TestTaskMarkComplete:
    """Tests for Task.mark_complete() method."""

    def test_mark_complete_sets_completed_true(self) -> None:
        """mark_complete() should set completed to True."""
        task = Task(id=1, title="Test task")

        task.mark_complete()

        assert task.completed is True

    def test_mark_complete_on_already_complete_task(self) -> None:
        """mark_complete() on complete task should remain complete (idempotent)."""
        task = Task(id=1, title="Test task", completed=True)

        task.mark_complete()

        assert task.completed is True


class TestTaskMarkIncomplete:
    """Tests for Task.mark_incomplete() method."""

    def test_mark_incomplete_sets_completed_false(self) -> None:
        """mark_incomplete() should set completed to False."""
        task = Task(id=1, title="Test task", completed=True)

        task.mark_incomplete()

        assert task.completed is False

    def test_mark_incomplete_on_already_incomplete_task(self) -> None:
        """mark_incomplete() on incomplete task should remain incomplete (idempotent)."""
        task = Task(id=1, title="Test task", completed=False)

        task.mark_incomplete()

        assert task.completed is False


class TestTaskUpdateTitle:
    """Tests for Task.update_title() method."""

    def test_update_title_with_valid_title(self) -> None:
        """update_title() should change the title."""
        task = Task(id=1, title="Old title")

        truncated = task.update_title("New title")

        assert task.title == "New title"
        assert truncated is False

    def test_update_title_strips_whitespace(self) -> None:
        """update_title() should strip leading/trailing whitespace."""
        task = Task(id=1, title="Old title")

        task.update_title("  New title  ")

        assert task.title == "New title"

    def test_update_title_raises_for_empty_string(self) -> None:
        """update_title() should raise ValidationError for empty string."""
        task = Task(id=1, title="Original")

        with pytest.raises(ValidationError, match="Task title cannot be empty"):
            task.update_title("")

        # Original title should be preserved
        assert task.title == "Original"

    def test_update_title_raises_for_whitespace_only(self) -> None:
        """update_title() should raise ValidationError for whitespace-only string."""
        task = Task(id=1, title="Original")

        with pytest.raises(ValidationError, match="Task title cannot be empty"):
            task.update_title("   ")

        # Original title should be preserved
        assert task.title == "Original"

    def test_update_title_truncates_long_title(self) -> None:
        """update_title() should truncate titles exceeding MAX_TITLE_LENGTH."""
        task = Task(id=1, title="Short")
        long_title = "x" * (MAX_TITLE_LENGTH + 50)

        truncated = task.update_title(long_title)

        assert len(task.title) == MAX_TITLE_LENGTH
        assert truncated is True

    def test_update_title_does_not_truncate_exact_length(self) -> None:
        """update_title() should not truncate titles at exactly MAX_TITLE_LENGTH."""
        task = Task(id=1, title="Short")
        exact_title = "x" * MAX_TITLE_LENGTH

        truncated = task.update_title(exact_title)

        assert len(task.title) == MAX_TITLE_LENGTH
        assert truncated is False
