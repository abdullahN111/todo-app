# Todo Backend API

This is the backend service for the Todo application, built with FastAPI and SQLModel, connecting to a Neon PostgreSQL database.

## Features

- FastAPI-based REST API
- SQLModel for database modeling and ORM
- Async PostgreSQL database operations
- Health check endpoint
- Task CRUD operations
- User-task relationship management
- **User Isolation**: Strict data isolation ensuring users can only access their own tasks
- JWT-based authentication and authorization

## Tech Stack

- Python 3.11+
- FastAPI
- SQLModel
- AsyncPG
- Neon PostgreSQL
- Uvicorn ASGI server

## Installation

1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your Neon PostgreSQL connection string
   ```

## Running the Application

```bash
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

## API Endpoints

- `GET /` - Root endpoint
- `GET /health` - Health check
- `GET /api/{user_id}/tasks/` - Get all tasks for a specific user (requires authentication)
- `GET /api/{user_id}/tasks/{task_id}` - Get a specific task for a user (requires authentication)
- `POST /api/{user_id}/tasks/` - Create a task for a user (requires authentication)
- `PUT /api/{user_id}/tasks/{task_id}` - Update a task for a user (requires authentication)
- `DELETE /api/{user_id}/tasks/{task_id}` - Delete a task for a user (requires authentication)
- `PATCH /api/{user_id}/tasks/{task_id}/complete` - Update task completion status (requires authentication)

**Note**: All `/api/{user_id}/*` endpoints enforce user isolation - users can only access resources that belong to them.

## Security

This application implements strict user data isolation:

- **JWT Authentication**: All protected endpoints require valid JWT tokens
- **User Isolation**: Users can only access their own data
- **Path Parameter Validation**: The user_id in the URL path must match the authenticated user
- **Database-Level Filtering**: All queries filter by user_id to prevent unauthorized access
- **Authorization Logging**: Failed access attempts are logged for security monitoring

## Testing

Run the tests using pytest:

```bash
pytest tests/
```

## Environment Variables

- `DATABASE_URL` - PostgreSQL connection string
- `ENVIRONMENT` - Environment name (development, production, etc.)

## Docker Support

To build and run with Docker:

```bash
# Build the image
docker build -t todo-backend .

# Run the container
docker run -p 8000:8000 -e DATABASE_URL="your_db_url" todo-backend
```