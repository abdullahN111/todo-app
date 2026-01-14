# In-Memory Python Console Todo Application

A simple console-based todo application that stores all data in memory. This application allows users to create, view, update, complete, and delete todo items through an interactive menu system.

## Features

- Create todo items with title and optional description
- View all todo items with clear indication of completion status
- Update existing todo items
- Mark todo items as complete/incomplete
- Delete todo items
- All data stored in memory only (no persistence)

## Requirements

- Python 3.8 or higher
- No external dependencies (uses only Python standard library)

## Usage

To run the application:

```bash
python -m todo_app.src.main
```

The application will present a menu with options to manage your todo items.

### Main Menu Options
Once the application starts, you'll see a menu with the following options:

1. **Add Todo** - Create a new todo item
   - Enter title when prompted
   - Optionally enter description
   - Item will be assigned a unique ID and added to the list

2. **View Todos** - Display all existing todo items
   - Shows all todos with their status (completed/pending)
   - Displays unique ID, title, and description

3. **Update Todo** - Modify an existing todo item
   - Enter the ID of the todo to update
   - Enter new title (or press Enter to keep current)
   - Enter new description (or press Enter to keep current)

4. **Toggle Completion** - Mark a todo as complete/incomplete
   - Enter the ID of the todo to toggle
   - Status will switch between complete/pending

5. **Delete Todo** - Remove a todo from memory
   - Enter the ID of the todo to delete
   - Confirmation will be requested before deletion

6. **Exit** - Quit the application
   - All data will be lost when exiting
   - No data is saved to external storage

### Expected Behavior
- Application maintains state only in memory during runtime
- All operations complete within 1-2 seconds
- User-friendly error messages for invalid operations
- Clear indication of completed vs pending tasks
- Unique ID assignment for each created task

## Project Structure

```
todo_app/
├── __init__.py
├── src/
│   ├── __init__.py
│   ├── models.py          # Todo data model
│   ├── operations.py      # Core todo operations
│   ├── cli_interface.py   # Console interface
│   └── main.py           # Application entry point
└── tests/
    ├── __init__.py
    ├── test_models.py
    ├── test_operations.py
    └── test_cli.py
```

## License

This project is created for educational purposes as part of a hackathon exercise.