# API Contract: Task Isolation with User Ownership

## Overview
This contract defines the API endpoints that enforce user isolation for task operations. All endpoints require authentication and validate that the authenticated user can only access resources they own.

## Authentication
All endpoints require a valid JWT token in the Authorization header:
```
Authorization: Bearer <jwt_token>
```

## Endpoints

### GET /users/{user_id}/tasks/
Retrieve all tasks owned by the specified user.

#### Parameters
- `user_id` (path): UUID of the user whose tasks to retrieve

#### Headers
- `Authorization`: Bearer token with valid JWT

#### Response Codes
- `200`: Success - returns array of tasks owned by the user
- `403`: Forbidden - user_id in path doesn't match authenticated user
- `401`: Unauthorized - invalid or missing token

#### Response Body (200)
```json
[
  {
    "id": "uuid",
    "title": "string",
    "description": "string",
    "completed": "boolean",
    "user_id": "uuid",
    "created_at": "datetime",
    "updated_at": "datetime"
  }
]
```

---

### GET /users/{user_id}/tasks/{task_id}
Retrieve a specific task if it belongs to the authenticated user.

#### Parameters
- `user_id` (path): UUID of the user whose task to retrieve
- `task_id` (path): UUID of the task to retrieve

#### Headers
- `Authorization`: Bearer token with valid JWT

#### Response Codes
- `200`: Success - returns the task data
- `403`: Forbidden - user_id in path doesn't match authenticated user
- `404`: Not Found - task doesn't exist OR doesn't belong to the user
- `401`: Unauthorized - invalid or missing token

#### Response Body (200)
```json
{
  "id": "uuid",
  "title": "string",
  "description": "string",
  "completed": "boolean",
  "user_id": "uuid",
  "created_at": "datetime",
  "updated_at": "datetime"
}
```

---

### POST /users/{user_id}/tasks/
Create a new task owned by the specified user.

#### Parameters
- `user_id` (path): UUID of the user who will own the task

#### Headers
- `Authorization`: Bearer token with valid JWT

#### Request Body
```json
{
  "title": "string",
  "description": "string",
  "completed": "boolean"
}
```

#### Response Codes
- `201`: Created - returns the newly created task
- `403`: Forbidden - user_id in path doesn't match authenticated user
- `401`: Unauthorized - invalid or missing token

#### Response Body (201)
```json
{
  "id": "uuid",
  "title": "string",
  "description": "string",
  "completed": "boolean",
  "user_id": "uuid",
  "created_at": "datetime",
  "updated_at": "datetime"
}
```

---

### PUT /users/{user_id}/tasks/{task_id}
Update a task if it belongs to the authenticated user.

#### Parameters
- `user_id` (path): UUID of the user whose task to update
- `task_id` (path): UUID of the task to update

#### Headers
- `Authorization`: Bearer token with valid JWT

#### Request Body
```json
{
  "title": "string",
  "description": "string",
  "completed": "boolean"
}
```

#### Response Codes
- `200`: Success - returns the updated task
- `403`: Forbidden - user_id in path doesn't match authenticated user
- `404`: Not Found - task doesn't exist OR doesn't belong to the user
- `401`: Unauthorized - invalid or missing token

#### Response Body (200)
```json
{
  "id": "uuid",
  "title": "string",
  "description": "string",
  "completed": "boolean",
  "user_id": "uuid",
  "created_at": "datetime",
  "updated_at": "datetime"
}
```

---

### DELETE /users/{user_id}/tasks/{task_id}
Delete a task if it belongs to the authenticated user.

#### Parameters
- `user_id` (path): UUID of the user whose task to delete
- `task_id` (path): UUID of the task to delete

#### Headers
- `Authorization`: Bearer token with valid JWT

#### Response Codes
- `200`: Success - returns confirmation message
- `403`: Forbidden - user_id in path doesn't match authenticated user
- `404`: Not Found - task doesn't exist OR doesn't belong to the user
- `401`: Unauthorized - invalid or missing token

#### Response Body (200)
```json
{
  "message": "Task deleted successfully"
}
```

## Security Requirements

### Path Parameter Validation
- All endpoints validate that the `{user_id}` path parameter matches the authenticated user ID from the JWT token
- If the path parameter doesn't match the JWT identity, return 403 Forbidden
- This prevents users from accessing other users' data by manipulating the URL

### Ownership Verification
- Before returning, modifying, or deleting a task, verify that the task belongs to the authenticated user
- Use the combination of task ID and user ID in database queries to ensure ownership
- Return 404 Not Found when a task exists but doesn't belong to the requesting user (to prevent information disclosure)

### Error Responses
- 403 Forbidden: When path parameter doesn't match JWT identity
- 404 Not Found: When task doesn't exist OR when task exists but belongs to another user
- 401 Unauthorized: When JWT token is invalid, expired, or missing

## Data Model Requirements

### Task Table
```sql
CREATE TABLE tasks (
    id UUID PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    completed BOOLEAN DEFAULT FALSE,
    user_id UUID NOT NULL,  -- Foreign key to users table
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_tasks_user_id ON tasks(user_id);
```

## Implementation Notes
- All database queries must filter by both task ID and user ID to ensure ownership
- The `user_id` in the JWT token takes precedence over the `user_id` in the path parameter (FR-011)
- Logging should capture authorization violations for security monitoring (FR-010)