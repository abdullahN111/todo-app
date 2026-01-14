"""
Custom error handling for the todo application.
"""


class TodoError(Exception):
    """
    Base exception class for todo-related errors.
    """
    pass


class TodoNotFoundError(TodoError):
    """
    Raised when a requested todo item is not found.
    """
    def __init__(self, todo_id: str):
        self.todo_id = todo_id
        super().__init__(f"Todo with ID '{todo_id}' not found")


class TodoValidationError(TodoError):
    """
    Raised when there's a validation error with todo data.
    """
    def __init__(self, message: str):
        self.message = message
        super().__init__(f"Validation error: {message}")


class TodoOperationError(TodoError):
    """
    Raised when there's an error performing a todo operation.
    """
    def __init__(self, message: str):
        self.message = message
        super().__init__(f"Operation error: {message}")