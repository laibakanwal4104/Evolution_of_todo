"""Task manager service for the todo application.

This module defines the TaskManager class which acts as the aggregate root
for all task operations, managing the in-memory task collection.
"""

from src.models.task import MAX_TITLE_LENGTH, Task
from src.services.exceptions import TaskNotFoundError, ValidationError


class TaskManager:
    """Manages the collection of tasks in memory.

    Acts as the aggregate root for task operations, providing CRUD operations
    and maintaining task collection state including ID generation.

    Attributes:
        _tasks: Internal storage mapping task ID to Task instance.
        _next_id: Counter for generating unique task IDs.
    """

    def __init__(self) -> None:
        """Initialize a new TaskManager with empty task collection."""
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def add_task(self, title: str) -> tuple[Task, bool]:
        """Add a new task with the given title.

        Args:
            title: The title for the new task.

        Returns:
            A tuple of (Task, truncated) where truncated is True if title was truncated.

        Raises:
            ValidationError: If the title is empty or whitespace-only.
        """
        validated_title, truncated = self._validate_title(title)
        task = Task(id=self._next_id, title=validated_title)
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task, truncated

    def get_task(self, task_id: int) -> Task:
        """Get a task by its ID.

        Args:
            task_id: The ID of the task to retrieve.

        Returns:
            The Task instance with the given ID.

        Raises:
            TaskNotFoundError: If no task exists with the given ID.
        """
        if task_id not in self._tasks:
            raise TaskNotFoundError(f"Task with ID {task_id} not found")
        return self._tasks[task_id]

    def get_all_tasks(self) -> list[Task]:
        """Get all tasks in the collection.

        Returns:
            A list of all Task instances, ordered by creation (ID order).
        """
        return list(self._tasks.values())

    def update_task(self, task_id: int, new_title: str) -> tuple[Task, bool]:
        """Update the title of an existing task.

        Args:
            task_id: The ID of the task to update.
            new_title: The new title for the task.

        Returns:
            A tuple of (Task, truncated) where truncated is True if title was truncated.

        Raises:
            TaskNotFoundError: If no task exists with the given ID.
            ValidationError: If the new title is empty or whitespace-only.
        """
        task = self.get_task(task_id)
        truncated = task.update_title(new_title)
        return task, truncated

    def delete_task(self, task_id: int) -> None:
        """Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete.

        Raises:
            TaskNotFoundError: If no task exists with the given ID.
        """
        if task_id not in self._tasks:
            raise TaskNotFoundError(f"Task with ID {task_id} not found")
        del self._tasks[task_id]

    def mark_complete(self, task_id: int) -> Task:
        """Mark a task as complete.

        Args:
            task_id: The ID of the task to mark complete.

        Returns:
            The updated Task instance.

        Raises:
            TaskNotFoundError: If no task exists with the given ID.
        """
        task = self.get_task(task_id)
        task.mark_complete()
        return task

    def mark_incomplete(self, task_id: int) -> Task:
        """Mark a task as incomplete.

        Args:
            task_id: The ID of the task to mark incomplete.

        Returns:
            The updated Task instance.

        Raises:
            TaskNotFoundError: If no task exists with the given ID.
        """
        task = self.get_task(task_id)
        task.mark_incomplete()
        return task

    def get_stats(self) -> dict[str, int]:
        """Get statistics about the task collection.

        Returns:
            A dictionary with 'total', 'completed', and 'incomplete' counts.
        """
        total = len(self._tasks)
        completed = sum(1 for t in self._tasks.values() if t.completed)
        return {
            "total": total,
            "completed": completed,
            "incomplete": total - completed,
        }

    def _validate_title(self, title: str) -> tuple[str, bool]:
        """Validate and normalize a task title.

        Args:
            title: The title to validate.

        Returns:
            A tuple of (validated_title, truncated) where truncated is True
            if the title was truncated to MAX_TITLE_LENGTH characters.

        Raises:
            ValidationError: If the title is empty or whitespace-only.
        """
        if not title or not title.strip():
            raise ValidationError("Task title cannot be empty")

        title = title.strip()
        truncated = False

        if len(title) > MAX_TITLE_LENGTH:
            title = title[:MAX_TITLE_LENGTH]
            truncated = True

        return title, truncated
