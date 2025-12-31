"""Custom exceptions for the todo application.

This module defines the exception hierarchy for business logic errors.
All custom exceptions inherit from TodoError base class.
"""


class TodoError(Exception):
    """Base exception for todo application errors.

    All custom exceptions in the todo application should inherit from this class.
    This allows for catching all todo-related errors with a single except clause.
    """

    pass


class TaskNotFoundError(TodoError):
    """Raised when a task ID does not exist in the task manager.

    This exception is raised when attempting to perform an operation
    (get, update, delete, mark complete/incomplete) on a task ID that
    does not exist in the current session.
    """

    pass


class ValidationError(TodoError):
    """Raised when input validation fails.

    This exception is raised when user input does not meet the
    validation requirements, such as empty task titles or titles
    exceeding the maximum length.
    """

    pass
