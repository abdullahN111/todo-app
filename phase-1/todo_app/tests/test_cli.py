"""
Unit tests for the CLIInterface class.
"""
import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
import sys
import os
# Add the parent directory to the path so we can import from src
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
from cli_interface import CLIInterface
from operations import TodoOperations
from errors import TodoNotFoundError, TodoValidationError


class TestCLIInterface(unittest.TestCase):
    """Test cases for the CLIInterface class."""

    def setUp(self):
        """Set up a CLIInterface instance for each test."""
        self.todo_ops = TodoOperations()
        self.cli = CLIInterface(self.todo_ops)

    def test_display_menu_outputs_correct_content(self):
        """Test that display_menu prints the correct menu."""
        # Capture printed output
        with patch('sys.stdout', new=StringIO()) as fake_out:
            self.cli.display_menu()
            output = fake_out.getvalue()

        # Check that key menu items are present
        self.assertIn("TODO APPLICATION MENU", output)
        self.assertIn("1. Add a new todo", output)
        self.assertIn("2. View all todos", output)
        self.assertIn("3. Update a todo", output)
        self.assertIn("4. Toggle completion status", output)
        self.assertIn("5. Delete a todo", output)
        self.assertIn("0. Exit", output)

    @patch('builtins.input', side_effect=['1'])
    def test_get_user_choice_valid_input(self, mock_input):
        """Test that get_user_choice returns correct value for valid input."""
        choice = self.cli.get_user_choice()
        self.assertEqual(choice, 1)

    @patch('builtins.input', side_effect=['invalid', '2'])
    def test_get_user_choice_invalid_then_valid_input(self, mock_input):
        """Test that get_user_choice handles invalid input and accepts valid input."""
        choice = self.cli.get_user_choice()
        self.assertEqual(choice, 2)

    @patch('builtins.input', side_effect=['9', '-1', '3'])
    def test_get_user_choice_out_of_range_then_valid_input(self, mock_input):
        """Test that get_user_choice handles out-of-range input and accepts valid input."""
        choice = self.cli.get_user_choice()
        self.assertEqual(choice, 3)

    @patch('builtins.input', side_effect=['Test Title', 'Test Description'])
    def test_add_todo_with_description(self, mock_input):
        """Test adding a todo with title and description."""
        initial_count = len(self.todo_ops.get_all_todos())

        self.cli.add_todo()

        todos = self.todo_ops.get_all_todos()
        self.assertEqual(len(todos), initial_count + 1)
        if len(todos) > 0:
            new_todo = todos[-1]  # Get the last added todo
            self.assertEqual(new_todo.title, "Test Title")
            self.assertEqual(new_todo.description, "Test Description")

    @patch('builtins.input', side_effect=['Test Title', ''])  # Empty description
    def test_add_todo_without_description(self, mock_input):
        """Test adding a todo with title but no description."""
        initial_count = len(self.todo_ops.get_all_todos())

        self.cli.add_todo()

        todos = self.todo_ops.get_all_todos()
        self.assertEqual(len(todos), initial_count + 1)
        if len(todos) > 0:
            new_todo = todos[-1]  # Get the last added todo
            self.assertEqual(new_todo.title, "Test Title")
            self.assertIsNone(new_todo.description)

    @patch('builtins.input', side_effect=[''])
    def test_add_todo_with_empty_title(self, mock_input):
        """Test that adding a todo with empty title shows an error."""
        initial_count = len(self.todo_ops.get_all_todos())

        with patch('sys.stdout', new=StringIO()) as fake_out:
            self.cli.add_todo()
            output = fake_out.getvalue()

        # Check that the error message was printed
        self.assertIn("Error: Title cannot be empty", output)
        # Check that no new todo was added
        todos = self.todo_ops.get_all_todos()
        self.assertEqual(len(todos), initial_count)

    def test_view_all_todos_with_empty_list(self):
        """Test viewing todos when the list is empty."""
        with patch('sys.stdout', new=StringIO()) as fake_out:
            self.cli.view_all_todos()
            output = fake_out.getvalue()

        self.assertIn("No todos found", output)

    def test_view_all_todos_with_items(self):
        """Test viewing todos when the list has items."""
        # Add a couple of todos
        self.todo_ops.add_todo(title="Todo 1", completed=False)
        self.todo_ops.add_todo(title="Todo 2", completed=True)

        with patch('sys.stdout', new=StringIO()) as fake_out:
            self.cli.view_all_todos()
            output = fake_out.getvalue()

        self.assertIn("Todo 1", output)
        self.assertIn("Todo 2", output)
        self.assertIn("○", output)  # Uncompleted symbol
        self.assertIn("✓", output)  # Completed symbol

    @patch('builtins.input', side_effect=['Test Title', 'Updated Title', 'Updated Description'])
    def test_update_todo(self, mock_input):
        """Test updating a todo's title and description."""
        # Add a todo first
        original_todo = self.todo_ops.add_todo(title="Test Title", description="Original Description")

        with patch('builtins.input', side_effect=[original_todo.id, 'Updated Title', 'Updated Description']):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                self.cli.update_todo()
                output = fake_out.getvalue()

        # Verify the todo was updated
        updated_todo = self.todo_ops.get_todo_by_id(original_todo.id)
        self.assertEqual(updated_todo.title, "Updated Title")
        self.assertEqual(updated_todo.description, "Updated Description")

    @patch('builtins.input', side_effect=['non-existent-id'])
    def test_update_todo_with_invalid_id(self, mock_input):
        """Test updating a todo with an invalid ID."""
        with patch('sys.stdout', new=StringIO()) as fake_out:
            self.cli.update_todo()
            output = fake_out.getvalue()

        self.assertIn("Error:", output)

    def test_toggle_completion(self):
        """Test toggling a todo's completion status."""
        # Add a todo
        todo = self.todo_ops.add_todo(title="Test Todo", completed=False)

        with patch('builtins.input', side_effect=[todo.id]):
            with patch('sys.stdout', new=StringIO()) as fake_out:
                self.cli.toggle_completion()
                output = fake_out.getvalue()

        # Verify the status was toggled
        toggled_todo = self.todo_ops.get_todo_by_id(todo.id)
        self.assertTrue(toggled_todo.completed)

    def test_delete_todo(self):
        """Test deleting a todo."""
        # Add a todo
        todo = self.todo_ops.add_todo(title="Test Todo")

        with patch('builtins.input', side_effect=[todo.id, 'y']):  # Confirm deletion
            with patch('sys.stdout', new=StringIO()) as fake_out:
                self.cli.delete_todo()
                output = fake_out.getvalue()

        # Verify the todo was deleted
        with self.assertRaises(KeyError):
            self.todo_ops.get_todo_by_id(todo.id)

    def test_view_completed_todos(self):
        """Test viewing completed todos."""
        # Add some todos with different completion statuses
        completed_todo = self.todo_ops.add_todo(title="Completed Todo", completed=True)
        pending_todo = self.todo_ops.add_todo(title="Pending Todo", completed=False)

        with patch('sys.stdout', new=StringIO()) as fake_out:
            self.cli.view_completed_todos()
            output = fake_out.getvalue()

        self.assertIn("Completed Todo", output)
        self.assertNotIn("Pending Todo", output)

    def test_view_pending_todos(self):
        """Test viewing pending todos."""
        # Add some todos with different completion statuses
        completed_todo = self.todo_ops.add_todo(title="Completed Todo", completed=True)
        pending_todo = self.todo_ops.add_todo(title="Pending Todo", completed=False)

        with patch('sys.stdout', new=StringIO()) as fake_out:
            self.cli.view_pending_todos()
            output = fake_out.getvalue()

        self.assertIn("Pending Todo", output)
        self.assertNotIn("Completed Todo", output)

    def test_show_help_displays_content(self):
        """Test that show_help displays help content."""
        with patch('sys.stdout', new=StringIO()) as fake_out:
            self.cli.show_help()
            output = fake_out.getvalue()

        self.assertIn("HELP", output)
        self.assertIn("FUNCTIONS:", output)
        self.assertIn("DATA PERSISTS ONLY IN MEMORY", output)

    def test_handle_choice_add_todo(self):
        """Test handling choice 1 (add todo)."""
        with patch.object(self.cli, 'add_todo') as mock_add:
            result = self.cli.handle_choice(1)
            mock_add.assert_called_once()
            self.assertTrue(result)  # Should continue

    def test_handle_choice_exit(self):
        """Test handling choice 0 (exit)."""
        result = self.cli.handle_choice(0)
        self.assertFalse(result)  # Should not continue

    def test_run_starts_main_loop(self):
        """Test that run method starts the main loop."""
        # Mock the methods called in the loop to avoid infinite execution
        with patch.object(self.cli, 'display_menu'):
            with patch.object(self.cli, 'get_user_choice', return_value=0):  # Exit immediately
                with patch.object(self.cli, 'handle_choice', return_value=False):
                    self.cli.run()  # Should complete without error


if __name__ == '__main__':
    unittest.main()