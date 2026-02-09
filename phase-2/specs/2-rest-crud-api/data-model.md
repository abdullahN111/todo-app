# Data Model: REST CRUD API Implementation

## Entity: Task

**Fields** (using existing SQLModel definitions):
- `id`: UUID (primary key, default: generated)
- `title`: String (required, min_length: 1, max_length: 200)
- `description`: String (optional, max_length: 1000)
- `is_completed`: Boolean (default: False)
- `user_id`: UUID (foreign key to User.id, required)
- `created_at`: DateTime (default: current timestamp)
- `updated_at`: DateTime (default: current timestamp, updated on change)

**Relationships** (existing):
- `owner`: Many-to-one relationship with User entity (back_populates: "tasks")

**Validation rules** (existing):
- Title must be 1-200 characters
- Description can be up to 1000 characters or null
- Task must belong to a valid user
- User can only access their own tasks (enforced at API level)

## API-Specific Models

### TaskCreate (Request Model)
- `title`: String (required, min_length: 1, max_length: 200)
- `description`: String (optional, max_length: 1000)
- `user_id`: UUID (required for API validation, though comes from URL path)

### TaskUpdate (Request Model)
- `title`: String (optional, min_length: 1, max_length: 200)
- `description`: String (optional, max_length: 1000)
- `is_completed`: Boolean (optional)
- `user_id`: UUID (optional)

### TaskRead (Response Model)
- `id`: UUID
- `title`: String
- `description`: String or null
- `is_completed`: Boolean
- `user_id`: UUID
- `created_at`: DateTime
- `updated_at`: DateTime

### TaskListResponse (Response Model)
- `tasks`: List[TaskRead]

### TaskStateUpdate (Request Model)
- `is_completed`: Boolean (required)

## State Transitions

**Task State Transitions** (for PATCH endpoint):
- `created` → `in-progress` → `completed` (via update operations)
- `completed` → `in-progress` (to reopen task)

## API Response Structures

### Successful Responses
- GET /api/{user_id}/tasks → 200 OK with TaskListResponse
- GET /api/{user_id}/tasks/{id} → 200 OK with TaskRead
- POST /api/{user_id}/tasks → 201 Created with TaskRead
- PUT /api/{user_id}/tasks/{id} → 200 OK with TaskRead
- PATCH /api/{user_id}/tasks/{id}/complete → 200 OK with TaskRead
- DELETE /api/{user_id}/tasks/{id} → 204 No Content

### Error Responses
- 400 Bad Request → Validation errors
- 404 Not Found → Task or user not found
- 422 Unprocessable Entity → Invalid request format