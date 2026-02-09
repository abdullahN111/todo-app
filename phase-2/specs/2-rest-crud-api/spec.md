# Feature Specification: REST CRUD API Implementation

**Feature Branch**: `2-rest-crud-api`
**Created**: 2026-01-19
**Status**: Draft
**Input**: User description: "REST API Implementation (CRUD Only)

Project:
Hackathon 2 — Phase II Todo App (Backend API)

Target audience:
Backend and full-stack developers using FastAPI + SQLModel

Spec focus:
Implement all Basic-Level Todo features via REST APIs, trusting user_id and without authentication

API features to build (5):

Task Listing

GET /api/{user_id}/tasks

GET /api/{user_id}/tasks/{id}

Task Management

POST /api/{user_id}/tasks

PUT /api/{user_id}/tasks/{id}

DELETE /api/{user_id}/tasks/{id}

Task State

PATCH /api/{user_id}/tasks/{id}/complete

Constraints

🚫 No auth / JWT

🚫 No user verification

✅ Trust user_id from URL

Outcome

REST-compliant CRUD API

Proper status codes and validation

Ready for auth enforcement in later specs"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Task Listing (Priority: P1)

Backend developers need to retrieve a list of tasks for a specific user via a REST API endpoint that follows proper HTTP conventions.

**Why this priority**: This is the most fundamental operation for a todo application - users need to see their tasks. Without the ability to list tasks, the application has limited utility.

**Independent Test**: Developers can make a GET request to `/api/{user_id}/tasks` and receive a properly formatted list of tasks belonging to that user, with appropriate HTTP status codes.

**Acceptance Scenarios**:

1. **Given** a valid user_id and existing tasks in the system, **When** a GET request is made to `/api/{user_id}/tasks`, **Then** the API returns a 200 OK status with a JSON array of task objects
2. **Given** a valid user_id with no tasks, **When** a GET request is made to `/api/{user_id}/tasks`, **Then** the API returns a 200 OK status with an empty JSON array

---

### User Story 2 - Individual Task Retrieval (Priority: P2)

Backend developers need to retrieve a specific task by its ID for a particular user via a REST API endpoint.

**Why this priority**: This enables detailed views of individual tasks and is essential for editing or viewing specific task details.

**Independent Test**: Developers can make a GET request to `/api/{user_id}/tasks/{task_id}` and receive the specific task data, or an appropriate error if the task doesn't exist.

**Acceptance Scenarios**:

1. **Given** a valid user_id and existing task_id, **When** a GET request is made to `/api/{user_id}/tasks/{task_id}`, **Then** the API returns a 200 OK status with the task object
2. **Given** a valid user_id and non-existent task_id, **When** a GET request is made to `/api/{user_id}/tasks/{task_id}`, **Then** the API returns a 404 Not Found status

---

### User Story 3 - Task Management Operations (Priority: P3)

Backend developers need to create, update, and delete tasks for a specific user via REST API endpoints that follow proper HTTP conventions.

**Why this priority**: These operations enable full task management capabilities, allowing users to maintain their todo lists.

**Independent Test**: Developers can create, update, and delete tasks through the respective API endpoints with appropriate HTTP status codes and validation.

**Acceptance Scenarios**:

1. **Given** valid task data, **When** a POST request is made to `/api/{user_id}/tasks`, **Then** the API returns a 201 Created status with the newly created task object
2. **Given** valid task data for update, **When** a PUT request is made to `/api/{user_id}/tasks/{task_id}`, **Then** the API returns a 200 OK status with the updated task object
3. **Given** an existing task, **When** a DELETE request is made to `/api/{user_id}/tasks/{task_id}`, **Then** the API returns a 204 No Content status

---

### User Story 4 - Task State Management (Priority: P4)

Backend developers need to update the completion state of a specific task via a dedicated REST API endpoint.

**Why this priority**: This enables users to mark tasks as complete/incomplete, which is a core functionality of todo applications.

**Independent Test**: Developers can make a PATCH request to `/api/{user_id}/tasks/{task_id}/complete` to update the completion status of a task.

**Acceptance Scenarios**:

1. **Given** an existing task, **When** a PATCH request is made to `/api/{user_id}/tasks/{task_id}/complete`, **Then** the API returns a 200 OK status with the updated task object reflecting the new completion state
2. **Given** a non-existent task, **When** a PATCH request is made to `/api/{user_id}/tasks/{task_id}/complete`, **Then** the API returns a 404 Not Found status

---

## Edge Cases

- What happens when the user_id in the URL doesn't correspond to an existing user?
- How does the system handle invalid data input for task creation/update operations?
- What occurs when attempting to access a non-existent task record?
- How does the system handle requests with malformed IDs?
- What happens when concurrent requests modify the same task simultaneously?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST provide a GET endpoint at `/api/{user_id}/tasks` to retrieve all tasks for a specific user
- **FR-002**: System MUST provide a GET endpoint at `/api/{user_id}/tasks/{id}` to retrieve a specific task for a user
- **FR-003**: System MUST provide a POST endpoint at `/api/{user_id}/tasks` to create a new task for a user
- **FR-004**: System MUST provide a PUT endpoint at `/api/{user_id}/tasks/{id}` to update an existing task for a user
- **FR-005**: System MUST provide a DELETE endpoint at `/api/{user_id}/tasks/{id}` to delete an existing task for a user
- **FR-006**: System MUST provide a PATCH endpoint at `/api/{user_id}/tasks/{id}/complete` to update the completion state of a task
- **FR-007**: System MUST return appropriate HTTP status codes (200, 201, 204, 404, 400, etc.) based on the operation outcome
- **FR-008**: System MUST validate input data and return appropriate error responses for invalid requests
- **FR-009**: System MUST trust the user_id from the URL path parameter without authentication verification
- **FR-010**: System MUST return properly formatted JSON responses for all API endpoints

### Key Entities

- **Task**: Represents a todo item with properties like id, title, description, completion status, and user association

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: All API endpoints respond with appropriate HTTP status codes within 500ms response time
- **SC-002**: Task creation, retrieval, update, and deletion operations complete with 99% success rate during testing
- **SC-003**: API returns properly formatted JSON responses that conform to established schema standards
- **SC-004**: Error handling provides clear, actionable feedback to API consumers with appropriate status codes