class TaskException(Exception):
    """Base exception for task operations."""


class TaskNotFoundException(TaskException):
    """Raised when a task cannot be found."""


class TaskValidationException(TaskException):
    """Raised when task validation fails."""
