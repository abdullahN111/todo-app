# API Contracts: Frontend Auth-Aware API Client

## Overview
This document defines the API contracts for the auth-aware frontend API client, specifying how the frontend communicates with the backend and handles authentication-related functionality.

## Authentication API Contracts

### Login Endpoint
**Request:**
```
POST /api/auth/login
Content-Type: application/json
```

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "securePassword123"
}
```

**Successful Response (200):**
```json
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": {
    "id": "user-123",
    "email": "user@example.com",
    "name": "John Doe"
  },
  "expiresAt": "2026-01-25T15:00:00Z"
}
```

**Error Response (401):**
```json
{
  "error": "Invalid credentials",
  "message": "Email or password is incorrect"
}
```

### Refresh Token Endpoint
**Request:**
```
POST /api/auth/refresh
Content-Type: application/json
Authorization: Bearer <refresh_token>
```

**Request Body:**
```json
{}
```

**Successful Response (200):**
```json
{
  "token": "new_jwt_token_here",
  "expiresAt": "2026-01-25T16:00:00Z"
}
```

**Error Response (401):**
```json
{
  "error": "Invalid or expired refresh token",
  "message": "Could not refresh authentication token"
}
```

### Logout Endpoint
**Request:**
```
POST /api/auth/logout
Authorization: Bearer <valid_token>
```

**Successful Response (200):**
```json
{
  "message": "Successfully logged out"
}
```

## Task API Contracts (with Authentication)

### Get User Tasks
**Request:**
```
GET /api/{user_id}/tasks
Authorization: Bearer <valid_jwt_token>
```

**Parameters:**
- `user_id` (path): The ID of the authenticated user (must match JWT sub)
- `status` (query, optional): Filter by task status ('active', 'completed', 'all')

**Successful Response (200):**
```json
[
  {
    "id": "task-123",
    "title": "Sample Task",
    "description": "A sample task description",
    "completed": false,
    "userId": "user-123",
    "createdAt": "2026-01-25T10:00:00Z",
    "updatedAt": "2026-01-25T10:00:00Z"
  }
]
```

**Error Response (401):**
```json
{
  "error": "Unauthorized",
  "message": "Invalid or expired token"
}
```

**Error Response (403):**
```json
{
  "error": "Forbidden",
  "message": "Cannot access another user's tasks"
}
```

### Get Specific Task
**Request:**
```
GET /api/{user_id}/tasks/{task_id}
Authorization: Bearer <valid_jwt_token>
```

**Parameters:**
- `user_id` (path): The ID of the authenticated user (must match JWT sub)
- `task_id` (path): The ID of the task to retrieve

**Successful Response (200):**
```json
{
  "id": "task-123",
  "title": "Sample Task",
  "description": "A sample task description",
  "completed": false,
  "userId": "user-123",
  "createdAt": "2026-01-25T10:00:00Z",
  "updatedAt": "2026-01-25T10:00:00Z"
}
```

### Create Task
**Request:**
```
POST /api/{user_id}/tasks
Content-Type: application/json
Authorization: Bearer <valid_jwt_token>
```

**Parameters:**
- `user_id` (path): The ID of the authenticated user (must match JWT sub)

**Request Body:**
```json
{
  "title": "New Task",
  "description": "Task description",
  "completed": false
}
```

**Successful Response (201):**
```json
{
  "id": "task-456",
  "title": "New Task",
  "description": "Task description",
  "completed": false,
  "userId": "user-123",
  "createdAt": "2026-01-25T10:00:00Z",
  "updatedAt": "2026-01-25T10:00:00Z"
}
```

### Update Task
**Request:**
```
PUT /api/{user_id}/tasks/{task_id}
Content-Type: application/json
Authorization: Bearer <valid_jwt_token>
```

**Parameters:**
- `user_id` (path): The ID of the authenticated user (must match JWT sub)
- `task_id` (path): The ID of the task to update

**Request Body:**
```json
{
  "title": "Updated Task Title",
  "description": "Updated description",
  "completed": true
}
```

**Successful Response (200):**
```json
{
  "id": "task-123",
  "title": "Updated Task Title",
  "description": "Updated description",
  "completed": true,
  "userId": "user-123",
  "createdAt": "2026-01-25T10:00:00Z",
  "updatedAt": "2026-01-25T11:00:00Z"
}
```

### Delete Task
**Request:**
```
DELETE /api/{user_id}/tasks/{task_id}
Authorization: Bearer <valid_jwt_token>
```

**Parameters:**
- `user_id` (path): The ID of the authenticated user (must match JWT sub)
- `task_id` (path): The ID of the task to delete

**Successful Response (204):**
```
Status: 204 No Content
```

### Update Task Completion Status
**Request:**
```
PATCH /api/{user_id}/tasks/{task_id}/complete
Content-Type: application/json
Authorization: Bearer <valid_jwt_token>
```

**Parameters:**
- `user_id` (path): The ID of the authenticated user (must match JWT sub)
- `task_id` (path): The ID of the task to update
- `is_completed` (query): Boolean indicating completion status

**Successful Response (200):**
```json
{
  "id": "task-123",
  "title": "Sample Task",
  "description": "A sample task description",
  "completed": true,
  "userId": "user-123",
  "createdAt": "2026-01-25T10:00:00Z",
  "updatedAt": "2026-01-25T11:00:00Z"
}
```

## Authentication Requirements

### JWT Token Format
All authenticated requests must include a JWT token in the Authorization header:
```
Authorization: Bearer <jwt_token_here>
```

### Token Validation
- All tokens must be valid and not expired
- The `user_id` in the URL path must match the `sub` claim in the JWT token
- Invalid tokens will result in 401 Unauthorized responses
- Expired tokens will result in 401 Unauthorized responses

### Error Handling
- **401 Unauthorized**: Invalid or expired token
- **403 Forbidden**: Attempt to access another user's resources
- **404 Not Found**: Resource does not exist or belongs to another user

## Frontend Integration Requirements

### Token Storage
- Store JWT tokens securely using appropriate mechanisms
- Validate tokens before making requests
- Implement automatic token refresh when approaching expiration

### Global Error Handling
- Intercept 401 responses globally across the application
- Redirect users to login page when authentication fails
- Clear authentication state when logout is triggered

### User Isolation
- Ensure all task operations are scoped to the authenticated user
- Prevent UI-level access to tasks belonging to other users
- Validate user context before rendering task-related components