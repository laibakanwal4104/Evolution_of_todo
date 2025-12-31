"""Task model for the todo application.

This module defines the Task dataclass representing a single todo item.
"""

from dataclasses import dataclass, field
from datetime import datetime

from src.services.exceptions import ValidationError

MAX_TITLE_LENGTH = 200


@dataclass
class Task:
    """Represents a single todo item.

    Attributes:
        id: Unique identifier (auto-generated sequential integer starting from 1)
        title: Text description of the task (1-200 characters, required)
        completed: Boolean status indicating whether the task is done (default: False)
        created_at: Timestamp when the task was created (auto-set on creation)
    """

    id: int
    title: str
    completed: bool = False
    created_at: datetime = field(default_factory=datetime.now)

    def mark_complete(self) -> None:
        """Mark the task as complete."""
        self.completed = True

    def mark_incomplete(self) -> None:
        """Mark the task as incomplete."""
        self.completed = False

    def update_title(self, new_title: str) -> bool:
        """Update the task title.

        Args:
            new_title: The new title for the task.

        Returns:
            True if the title was truncated, False otherwise.

        Raises:
            ValidationError: If the new title is empty or whitespace-only.
        """
        if not new_title or not new_title.strip():
            raise ValidationError("Task title cannot be empty")

        title = new_title.strip()
        truncated = False

        if len(title) > MAX_TITLE_LENGTH:
            title = title[:MAX_TITLE_LENGTH]
            truncated = True

        self.title = title
        return truncated
