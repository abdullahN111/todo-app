# Data Model: In-Memory Python Console Todo Application

## Todo Entity

### Properties
- **id** (string)
  - Type: String representation of UUID
  - Required: Yes
  - Unique: Yes
  - Format: Generated using uuid.uuid4()
  - Validation: Must be valid UUID format when referenced

- **title** (string)
  - Type: String
  - Required: Yes
  - Min Length: 1 character
  - Max Length: 200 characters
  - Validation: Cannot be empty or whitespace only

- **description** (string)
  - Type: String
  - Required: No (nullable)
  - Max Length: 1000 characters
  - Default: None/empty string
  - Validation: Optional field, can be empty

- **completed** (boolean)
  - Type: Boolean
  - Required: Yes
  - Default: False
  - Values: true/false only
  - Validation: Strict boolean values only

### Relationships
- **Todo List**: Collection of Todo entities stored as a Python list in memory

### State Transitions
- **Pending → Completed**: When user marks task as complete
- **Completed → Pending**: When user marks task as incomplete
- **Created**: New Todo starts in pending state (completed=False)
- **Deleted**: Todo is removed from the in-memory collection

### Validation Rules
- All required fields must be present during creation
- Title must not be empty or consist only of whitespace
- ID must be unique within the application session
- ID format must be a valid UUID when referenced for updates/deletes
- Description, if provided, should not exceed 1000 characters

### Example Representation
```python
{
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "title": "Complete project documentation",
    "description": "Write comprehensive docs for the project",
    "completed": False
}
```

### In-Memory Collection Structure
- **Type**: Python list of Todo dictionaries
- **Variable name**: `todo_list` or similar
- **Initialization**: Empty list at application startup
- **Operations**: Standard list operations (append, remove, iterate)