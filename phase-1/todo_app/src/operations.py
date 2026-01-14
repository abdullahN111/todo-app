"""
Core todo operations for the console application.
All operations work with an in-memory list of Todo objects.
"""
from typing import List, Dict, Optional
from .models import Todo
from .errors import TodoNotFoundError, TodoValidationError


class TodoOperations:
    """
    Manages all operations on Todo items including add, update, delete, and toggle completion.
    All data is stored in memory using a list of Todo objects.
    """

    def __init__(self):
        """Initialize with an empty in-memory list of todos."""
        self.todos: List[Todo] = []

    def add_todo(self, title: str, description: Optional[str] = None) -> Todo:
        """
        Create a new todo item with a unique ID and add it to the in-memory list.

        Args:
            title: The title of the todo item (required)
            description: Optional description of the todo item

        Returns:
            The created Todo object

        Raises:
            ValueError: If title is empty or invalid
        """
        # Create a new Todo object (validation happens in Todo.__init__)
        new_todo = Todo(title=title, description=description, completed=False)
        self.todos.append(new_todo)
        return new_todo

    def get_all_todos(self) -> List[Todo]:
        """
        Retrieve all todo items from memory.

        Returns:
            List of all Todo objects
        """
        return self.todos.copy()  # Return a copy to prevent external modification

    def get_todo_by_id(self, todo_id: str) -> Todo:
        """
        Retrieve a specific todo item by its ID.

        Args:
            todo_id: The ID of the todo item to retrieve

        Returns:
            The Todo object with the specified ID

        Raises:
            TodoNotFoundError: If no todo with the specified ID exists
        """
        for todo in self.todos:
            if todo.id == todo_id:
                return todo
        raise TodoNotFoundError(todo_id)

    def update_todo(self, todo_id: str, title: Optional[str] = None, description: Optional[str] = None) -> Todo:
        """
        Update the title and/or description of an existing todo item.

        Args:
            todo_id: The ID of the todo item to update
            title: New title (if provided)
            description: New description (if provided)

        Returns:
            The updated Todo object

        Raises:
            TodoNotFoundError: If no todo with the specified ID exists
            TodoValidationError: If new title is invalid
        """
        # Check if todo exists (will raise TodoNotFoundError if not found)
        try:
            todo = self.get_todo_by_id(todo_id)
        except TodoNotFoundError:
            raise

        # Update title if provided
        if title is not None:
            # Validate the new title (validation happens in Todo.__init__)
            try:
                temp_todo = Todo(title=title, description="", completed=False)
            except ValueError as e:
                raise TodoValidationError(str(e))
            todo.title = title

        # Update description if provided
        if description is not None:
            # Validate description length
            if len(description) > 1000:
                raise TodoValidationError(f"Description exceeds maximum length of 1000 characters: {len(description)} provided")
            todo.description = description

        return todo

    def toggle_completion(self, todo_id: str) -> Todo:
        """
        Toggle the completion status of a todo item.

        Args:
            todo_id: The ID of the todo item to toggle

        Returns:
            The updated Todo object with toggled completion status

        Raises:
            TodoNotFoundError: If no todo with the specified ID exists
        """
        todo = self.get_todo_by_id(todo_id)
        todo.completed = not todo.completed
        return todo

    def delete_todo(self, todo_id: str) -> bool:
        """
        Remove a todo item from memory.

        Args:
            todo_id: The ID of the todo item to delete

        Returns:
            True if the todo was successfully deleted, False otherwise

        Raises:
            TodoNotFoundError: If no todo with the specified ID exists
        """
        for i, todo in enumerate(self.todos):
            if todo.id == todo_id:
                del self.todos[i]
                return True
        raise TodoNotFoundError(todo_id)

    def get_completed_todos(self) -> List[Todo]:
        """
        Retrieve only the completed todo items.

        Returns:
            List of completed Todo objects
        """
        return [todo for todo in self.todos if todo.completed]

    def get_pending_todos(self) -> List[Todo]:
        """
        Retrieve only the pending (not completed) todo items.

        Returns:
            List of pending Todo objects
        """
        return [todo for todo in self.todos if not todo.completed]