"""
Unit tests for the TodoOperations class.
"""
import unittest
import sys
import os
# Add the parent directory to the path so we can import from src
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
from operations import TodoOperations
from models import Todo
from errors import TodoNotFoundError, TodoValidationError


class TestTodoOperations(unittest.TestCase):
    """Test cases for the TodoOperations class."""

    def setUp(self):
        """Set up a fresh TodoOperations instance for each test."""
        self.ops = TodoOperations()

    def test_add_todo_creates_new_item(self):
        """Test that adding a todo creates a new item."""
        title = "Test Todo"
        description = "Test Description"

        todo = self.ops.add_todo(title=title, description=description)

        self.assertEqual(len(self.ops.todos), 1)
        self.assertEqual(todo.title, title)
        self.assertEqual(todo.description, description)
        self.assertFalse(todo.completed)

    def test_get_all_todos_returns_list(self):
        """Test that get_all_todos returns a list of todos."""
        # Add some todos
        todo1 = self.ops.add_todo(title="Todo 1")
        todo2 = self.ops.add_todo(title="Todo 2")

        todos = self.ops.get_all_todos()

        self.assertEqual(len(todos), 2)
        self.assertIn(todo1, todos)
        self.assertIn(todo2, todos)

    def test_get_all_todos_returns_copy(self):
        """Test that get_all_todos returns a copy, not the original list."""
        original_list = self.ops.todos
        returned_list = self.ops.get_all_todos()

        self.assertIsNot(returned_list, original_list)

    def test_get_todo_by_id_finds_existing_todo(self):
        """Test that get_todo_by_id finds an existing todo."""
        original_todo = self.ops.add_todo(title="Test Todo")

        found_todo = self.ops.get_todo_by_id(original_todo.id)

        self.assertEqual(found_todo.id, original_todo.id)
        self.assertEqual(found_todo.title, original_todo.title)

    def test_get_todo_by_id_raises_error_for_nonexistent_id(self):
        """Test that get_todo_by_id raises TodoNotFoundError for non-existent ID."""
        with self.assertRaises(TodoNotFoundError) as context:
            self.ops.get_todo_by_id("non-existent-id")
        self.assertIn("not found", str(context.exception))

    def test_update_todo_updates_title(self):
        """Test that update_todo updates the title."""
        original_todo = self.ops.add_todo(title="Original Title")

        updated_todo = self.ops.update_todo(todo_id=original_todo.id, title="Updated Title")

        self.assertEqual(updated_todo.title, "Updated Title")
        # Verify it's the same object in the list
        self.assertEqual(self.ops.todos[0].title, "Updated Title")

    def test_update_todo_updates_description(self):
        """Test that update_todo updates the description."""
        original_todo = self.ops.add_todo(title="Test Todo", description="Original Description")

        updated_todo = self.ops.update_todo(todo_id=original_todo.id, description="Updated Description")

        self.assertEqual(updated_todo.description, "Updated Description")
        # Verify it's the same object in the list
        self.assertEqual(self.ops.todos[0].description, "Updated Description")

    def test_update_todo_updates_both_fields(self):
        """Test that update_todo updates both title and description."""
        original_todo = self.ops.add_todo(title="Original Title", description="Original Description")

        updated_todo = self.ops.update_todo(
            todo_id=original_todo.id,
            title="Updated Title",
            description="Updated Description"
        )

        self.assertEqual(updated_todo.title, "Updated Title")
        self.assertEqual(updated_todo.description, "Updated Description")
        # Verify it's the same object in the list
        self.assertEqual(self.ops.todos[0].title, "Updated Title")
        self.assertEqual(self.ops.todos[0].description, "Updated Description")

    def test_update_todo_raises_error_for_nonexistent_id(self):
        """Test that update_todo raises TodoNotFoundError for non-existent ID."""
        with self.assertRaises(TodoNotFoundError) as context:
            self.ops.update_todo(todo_id="non-existent-id", title="New Title")
        self.assertIn("not found", str(context.exception))

    def test_toggle_completion_changes_status(self):
        """Test that toggle_completion changes the completion status."""
        todo = self.ops.add_todo(title="Test Todo", completed=False)

        # Toggle from False to True
        toggled_todo = self.ops.toggle_completion(todo.id)

        self.assertTrue(toggled_todo.completed)

        # Toggle from True back to False
        toggled_again = self.ops.toggle_completion(todo.id)

        self.assertFalse(toggled_again.completed)

    def test_toggle_completion_raises_error_for_nonexistent_id(self):
        """Test that toggle_completion raises TodoNotFoundError for non-existent ID."""
        with self.assertRaises(TodoNotFoundError) as context:
            self.ops.toggle_completion("non-existent-id")
        self.assertIn("not found", str(context.exception))

    def test_delete_todo_removes_item(self):
        """Test that delete_todo removes the item from the list."""
        todo = self.ops.add_todo(title="Test Todo")

        result = self.ops.delete_todo(todo.id)

        self.assertTrue(result)
        self.assertEqual(len(self.ops.todos), 0)

    def test_delete_todo_raises_error_for_nonexistent_id(self):
        """Test that delete_todo raises TodoNotFoundError for non-existent ID."""
        with self.assertRaises(TodoNotFoundError) as context:
            self.ops.delete_todo("non-existent-id")
        self.assertIn("not found", str(context.exception))

    def test_get_completed_todos_filters_correctly(self):
        """Test that get_completed_todos returns only completed todos."""
        completed_todo = self.ops.add_todo(title="Completed Todo", completed=True)
        pending_todo = self.ops.add_todo(title="Pending Todo", completed=False)

        completed_todos = self.ops.get_completed_todos()

        self.assertEqual(len(completed_todos), 1)
        self.assertIn(completed_todo, completed_todos)
        self.assertNotIn(pending_todo, completed_todos)

    def test_get_pending_todos_filters_correctly(self):
        """Test that get_pending_todos returns only pending todos."""
        completed_todo = self.ops.add_todo(title="Completed Todo", completed=True)
        pending_todo = self.ops.add_todo(title="Pending Todo", completed=False)

        pending_todos = self.ops.get_pending_todos()

        self.assertEqual(len(pending_todos), 1)
        self.assertIn(pending_todo, pending_todos)
        self.assertNotIn(completed_todo, pending_todos)

    def test_empty_lists_when_no_todos_exist(self):
        """Test that filtering methods return empty lists when no todos exist."""
        completed_todos = self.ops.get_completed_todos()
        pending_todos = self.ops.get_pending_todos()

        self.assertEqual(len(completed_todos), 0)
        self.assertEqual(len(pending_todos), 0)


if __name__ == '__main__':
    unittest.main()