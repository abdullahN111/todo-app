#!/usr/bin/env python3
"""
Simple test to verify the todo application works correctly.
"""
import sys
import os
# Add the todo_app directory to the path so we can import from it
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'todo_app'))

from src.operations import TodoOperations
from src.models import Todo

def test_basic_functionality():
    """Test basic functionality of the todo application."""
    print("Testing basic functionality...")

    # Create operations instance
    ops = TodoOperations()

    # Test adding a todo
    todo = ops.add_todo("Test todo", "Test description")
    print(f"SUCCESS: Added todo: {todo.title}")

    # Test getting all todos
    all_todos = ops.get_all_todos()
    assert len(all_todos) == 1
    print("SUCCESS: Retrieved all todos")

    # Test getting todo by ID
    found_todo = ops.get_todo_by_id(todo.id)
    assert found_todo.id == todo.id
    print("SUCCESS: Retrieved todo by ID")

    # Test updating todo
    updated_todo = ops.update_todo(todo.id, title="Updated todo", description="Updated description")
    assert updated_todo.title == "Updated todo"
    print("SUCCESS: Updated todo")

    # Test toggling completion
    toggled_todo = ops.toggle_completion(todo.id)
    assert toggled_todo.completed == True
    print("SUCCESS: Toggled completion status")

    # Test deleting todo
    result = ops.delete_todo(todo.id)
    assert result == True
    assert len(ops.get_all_todos()) == 0
    print("SUCCESS: Deleted todo")

    print("\nSUCCESS: All basic functionality tests passed!")

if __name__ == "__main__":
    test_basic_functionality()