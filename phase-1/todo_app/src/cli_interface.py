"""
Menu-driven console interface for the todo application.
Provides user interaction with the todo operations.
"""
from typing import Optional
from .operations import TodoOperations
from .models import Todo
from .errors import TodoNotFoundError, TodoValidationError


class CLIInterface:
    """
    Handles all console-based user interactions for the todo application.
    """

    def __init__(self, todo_ops: TodoOperations):
        """
        Initialize the CLI interface with todo operations.

        Args:
            todo_ops: Instance of TodoOperations to manage todos
        """
        self.todo_ops = todo_ops

    def display_menu(self):
        """Display the main menu options to the user."""
        print("\n" + "="*50)
        print("           TODO APPLICATION MENU")
        print("="*50)
        print("1. Add a new todo")
        print("2. View all todos")
        print("3. Update a todo")
        print("4. Toggle completion status")
        print("5. Delete a todo")
        print("6. View completed todos")
        print("7. View pending todos")
        print("8. Help")
        print("0. Exit")
        print("="*50)

    def get_user_choice(self) -> int:
        """
        Get and validate user's menu choice.

        Returns:
            Integer representing user's choice (0-8)
        """
        while True:
            try:
                choice = int(input("\nEnter your choice (0-8): "))
                if 0 <= choice <= 8:
                    return choice
                else:
                    print("Invalid choice. Please enter a number between 0 and 8.")
            except ValueError:
                print("Invalid input. Please enter a number.")

    def add_todo(self):
        """Handle adding a new todo item."""
        print("\n--- Add New Todo ---")
        title = input("Enter todo title: ").strip()

        if not title:
            print("Error: Title cannot be empty.")
            return

        description_input = input("Enter description (optional, press Enter to skip): ").strip()
        description = description_input if description_input else None

        try:
            new_todo = self.todo_ops.add_todo(title=title, description=description)
            print(f"Successfully added todo: {new_todo}")
        except ValueError as e:
            print(f"Error adding todo: {e}")

    def view_all_todos(self):
        """Display all todo items."""
        print("\n--- All Todos ---")
        todos = self.todo_ops.get_all_todos()

        if not todos:
            print("No todos found.")
            return

        for todo in todos:
            status_symbol = "✓" if todo.completed else "○"
            print(f"{status_symbol} [{todo.id}] {todo.title}")
            if todo.description:
                print(f"    Description: {todo.description}")

    def update_todo(self):
        """Handle updating an existing todo item."""
        print("\n--- Update Todo ---")
        if not self.todo_ops.get_all_todos():
            print("No todos available to update.")
            return

        self.view_all_todos()
        todo_id = input("\nEnter the ID of the todo to update: ").strip()

        try:
            # Check if todo exists
            existing_todo = self.todo_ops.get_todo_by_id(todo_id)
            print(f"Updating todo: {existing_todo}")

            new_title = input(f"Enter new title (current: '{existing_todo.title}', press Enter to keep): ").strip()
            new_title = new_title if new_title else existing_todo.title

            new_desc = input(f"Enter new description (current: '{existing_todo.description}', press Enter to keep): ").strip()
            new_desc = new_desc if new_desc != "" else existing_todo.description

            updated_todo = self.todo_ops.update_todo(
                todo_id=todo_id,
                title=new_title,
                description=new_desc
            )
            print(f"Successfully updated todo: {updated_todo}")
        except TodoNotFoundError as e:
            print(f"Error: {e}")
        except TodoValidationError as e:
            print(f"Error updating todo: {e}")

    def toggle_completion(self):
        """Handle toggling the completion status of a todo."""
        print("\n--- Toggle Completion ---")
        if not self.todo_ops.get_all_todos():
            print("No todos available to toggle.")
            return

        self.view_all_todos()
        todo_id = input("\nEnter the ID of the todo to toggle: ").strip()

        try:
            toggled_todo = self.todo_ops.toggle_completion(todo_id)
            status = "completed" if toggled_todo.completed else "pending"
            print(f"Successfully marked todo as {status}: {toggled_todo}")
        except TodoNotFoundError as e:
            print(f"Error: {e}")

    def delete_todo(self):
        """Handle deleting a todo item."""
        print("\n--- Delete Todo ---")
        if not self.todo_ops.get_all_todos():
            print("No todos available to delete.")
            return

        self.view_all_todos()
        todo_id = input("\nEnter the ID of the todo to delete: ").strip()

        confirm = input(f"Are you sure you want to delete todo with ID {todo_id}? (y/N): ").lower().strip()
        if confirm not in ['y', 'yes']:
            print("Deletion cancelled.")
            return

        try:
            deleted = self.todo_ops.delete_todo(todo_id)
            if deleted:
                print(f"Successfully deleted todo with ID: {todo_id}")
        except TodoNotFoundError as e:
            print(f"Error: {e}")

    def view_completed_todos(self):
        """Display only completed todo items."""
        print("\n--- Completed Todos ---")
        completed_todos = self.todo_ops.get_completed_todos()

        if not completed_todos:
            print("No completed todos found.")
            return

        for todo in completed_todos:
            print(f"✓ [{todo.id}] {todo.title}")
            if todo.description:
                print(f"    Description: {todo.description}")

    def view_pending_todos(self):
        """Display only pending todo items."""
        print("\n--- Pending Todos ---")
        pending_todos = self.todo_ops.get_pending_todos()

        if not pending_todos:
            print("No pending todos found.")
            return

        for todo in pending_todos:
            print(f"○ [{todo.id}] {todo.title}")
            if todo.description:
                print(f"    Description: {todo.description}")

    def show_help(self):
        """Display help information."""
        print("\n" + "="*60)
        print("                           HELP")
        print("="*60)
        print("This is a console-based todo application that stores all data in memory.")
        print("All data will be lost when the application exits.")
        print()
        print("FUNCTIONS:")
        print("1. Add a new todo: Create a new todo item with title and optional description")
        print("2. View all todos: Display all todos with their completion status")
        print("3. Update a todo: Modify the title or description of an existing todo")
        print("4. Toggle completion: Change a todo's status from complete/incomplete")
        print("5. Delete a todo: Remove a todo from memory")
        print("6. View completed todos: Show only completed todos")
        print("7. View pending todos: Show only pending todos")
        print("8. Help: Display this help message")
        print("0. Exit: Quit the application")
        print()
        print("DATA PERSISTS ONLY IN MEMORY - WILL BE LOST ON EXIT!")
        print("="*60)

    def handle_choice(self, choice: int) -> bool:
        """
        Handle the user's menu choice.

        Args:
            choice: Integer representing the user's choice

        Returns:
            True if the application should continue, False if it should exit
        """
        if choice == 1:
            self.add_todo()
        elif choice == 2:
            self.view_all_todos()
        elif choice == 3:
            self.update_todo()
        elif choice == 4:
            self.toggle_completion()
        elif choice == 5:
            self.delete_todo()
        elif choice == 6:
            self.view_completed_todos()
        elif choice == 7:
            self.view_pending_todos()
        elif choice == 8:
            self.show_help()
        elif choice == 0:
            print("\nThank you for using the Todo Application. Goodbye!")
            return False

        return True

    def run(self):
        """Run the main CLI loop."""
        print("Welcome to the In-Memory Python Console Todo Application!")
        print("All data is stored in memory and will be lost when the application exits.")

        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if not self.handle_choice(choice):
                break