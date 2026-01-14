"""
Unit tests for the Todo model.
"""
import unittest
import uuid
import sys
import os
# Add the parent directory to the path so we can import from src
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
from models import Todo


class TestTodoModel(unittest.TestCase):
    """Test cases for the Todo model."""

    def test_create_todo_with_valid_data(self):
        """Test creating a todo with valid data."""
        title = "Test Todo"
        description = "Test Description"
        todo = Todo(title=title, description=description, completed=False)

        self.assertEqual(todo.title, title)
        self.assertEqual(todo.description, description)
        self.assertFalse(todo.completed)
        self.assertIsNotNone(todo.id)
        self.assertIsInstance(uuid.UUID(todo.id), uuid.UUID)

    def test_create_todo_without_description(self):
        """Test creating a todo without description (should use None)."""
        title = "Test Todo"
        todo = Todo(title=title)

        self.assertEqual(todo.title, title)
        self.assertIsNone(todo.description)
        self.assertFalse(todo.completed)
        self.assertIsNotNone(todo.id)

    def test_create_todo_with_completed_true(self):
        """Test creating a todo with completed=True."""
        title = "Test Todo"
        todo = Todo(title=title, completed=True)

        self.assertEqual(todo.title, title)
        self.assertTrue(todo.completed)

    def test_create_todo_with_custom_id(self):
        """Test creating a todo with a custom ID."""
        title = "Test Todo"
        custom_id = "custom-uuid-test"
        todo = Todo(title=title, todo_id=custom_id)

        self.assertEqual(todo.id, custom_id)
        self.assertEqual(todo.title, title)

    def test_empty_title_raises_error(self):
        """Test that creating a todo with empty title raises ValueError."""
        with self.assertRaises(ValueError) as context:
            Todo(title="")
        self.assertIn("Title cannot be empty", str(context.exception))

    def test_whitespace_only_title_raises_error(self):
        """Test that creating a todo with whitespace-only title raises ValueError."""
        with self.assertRaises(ValueError) as context:
            Todo(title="   ")
        self.assertIn("Title cannot be empty", str(context.exception))

    def test_long_title_raises_error(self):
        """Test that creating a todo with a title exceeding 200 chars raises ValueError."""
        long_title = "A" * 201
        with self.assertRaises(ValueError) as context:
            Todo(title=long_title)
        self.assertIn("Title exceeds maximum length", str(context.exception))

    def test_long_description_raises_error(self):
        """Test that creating a todo with a description exceeding 1000 chars raises ValueError."""
        long_description = "A" * 1001
        with self.assertRaises(ValueError) as context:
            Todo(title="Test", description=long_description)
        self.assertIn("Description exceeds maximum length", str(context.exception))

    def test_to_dict_method(self):
        """Test converting Todo object to dictionary."""
        title = "Test Todo"
        description = "Test Description"
        todo = Todo(title=title, description=description, completed=True)

        todo_dict = todo.to_dict()

        self.assertEqual(todo_dict["id"], todo.id)
        self.assertEqual(todo_dict["title"], title)
        self.assertEqual(todo_dict["description"], description)
        self.assertEqual(todo_dict["completed"], True)

    def test_from_dict_method(self):
        """Test creating Todo object from dictionary."""
        data = {
            "id": "test-uuid",
            "title": "Test Todo",
            "description": "Test Description",
            "completed": True
        }

        todo = Todo.from_dict(data)

        self.assertEqual(todo.id, data["id"])
        self.assertEqual(todo.title, data["title"])
        self.assertEqual(todo.description, data["description"])
        self.assertEqual(todo.completed, data["completed"])

    def test_repr_method(self):
        """Test string representation of Todo object."""
        # Test completed todo
        completed_todo = Todo(title="Completed Todo", completed=True)
        repr_str = repr(completed_todo)
        self.assertIn("✓", repr_str)
        self.assertIn("Completed Todo", repr_str)
        self.assertIn(completed_todo.id, repr_str)

        # Test pending todo
        pending_todo = Todo(title="Pending Todo", completed=False)
        repr_str = repr(pending_todo)
        self.assertIn("○", repr_str)
        self.assertIn("Pending Todo", repr_str)
        self.assertIn(pending_todo.id, repr_str)


if __name__ == '__main__':
    unittest.main()