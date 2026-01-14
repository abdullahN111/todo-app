# Quickstart Guide: In-Memory Python Console Todo Application

## Overview
This guide provides instructions for setting up and running the console-based todo application. The application runs entirely in memory with no external dependencies.

## Prerequisites
- Python 3.8 or higher
- Access to Python standard library (no external packages required)

## Installation
No installation required. The application uses only Python standard library modules.

## Running the Application

### Direct Execution
1. Navigate to the application source directory
2. Run the main application file:
   ```bash
   python src/todo_app/main.py
   ```

### From Source Root
```bash
python -m src.todo_app.main
```

## Usage Instructions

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

### Input Validation
- Empty titles are not allowed when creating/updating
- Invalid IDs will result in error messages
- Only numeric IDs that exist in the system are accepted

### Keyboard Shortcuts
- Ctrl+C: Force exit (graceful shutdown)

## Expected Behavior
- Application maintains state only in memory during runtime
- All operations complete within 1-2 seconds
- User-friendly error messages for invalid operations
- Clear indication of completed vs pending tasks
- Unique ID assignment for each created task

## Troubleshooting

### Common Issues
- **"Invalid ID" Error**: Verify the ID exists in the current todo list
- **Empty Title Error**: Titles must contain at least one non-whitespace character
- **Slow Response**: May indicate system resource constraints

### Error Recovery
- Invalid inputs return to main menu without changing state
- Application continues running after error messages
- Data remains intact unless explicitly deleted