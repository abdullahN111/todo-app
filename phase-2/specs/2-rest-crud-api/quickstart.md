# Quickstart Guide: REST CRUD API Implementation

## Prerequisites
- Python 3.11+
- pip package manager
- Existing backend infrastructure from the backend foundation feature
- Environment where you can run Python applications

## Setup Instructions

### 1. Navigate to Project
```bash
cd hackathon-2/phase-2
```

### 2. Activate Virtual Environment (if not already active)
```bash
source backend/venv/bin/activate  # On Windows: backend\venv\Scripts\activate
```

### 3. Ensure Dependencies are Installed
```bash
cd backend
pip install -r requirements.txt
```

### 4. Environment Configuration
Ensure your `.env` file contains the required database configuration:
```env
DATABASE_URL=postgresql+asyncpg://username:password@ep-xxxxxx.us-east-1.aws.neon.tech/dbname
ENVIRONMENT=development
```

## Running the Application

### 1. Start the Development Server
```bash
cd backend
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

### 2. Access the Application
- API Documentation: http://localhost:8000/docs
- Alternative Docs: http://localhost:8000/redoc
- Health Check: http://localhost:8000/health

## Testing the REST API

### 1. Create a Task
```bash
curl -X POST http://localhost:8000/api/123e4567-e89b-12d3-a456-426614174000/tasks \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Sample Task",
    "description": "This is a sample task"
  }'
```

### 2. Retrieve All Tasks for a User
```bash
curl http://localhost:8000/api/123e4567-e89b-12d3-a456-426614174000/tasks
```

### 3. Retrieve a Specific Task
```bash
curl http://localhost:8000/api/123e4567-e89b-12d3-a456-426614174000/tasks/789e4567-e89b-12d3-a456-426614174001
```

### 4. Update a Task
```bash
curl -X PUT http://localhost:8000/api/123e4567-e89b-12d3-a456-426614174000/tasks/789e4567-e89b-12d3-a456-426614174001 \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Updated Task Title",
    "description": "Updated description"
  }'
```

### 5. Toggle Task Completion
```bash
curl -X PATCH http://localhost:8000/api/123e4567-e89b-12d3-a456-426614174000/tasks/789e4567-e89b-12d3-a456-426614174001/complete \
  -H "Content-Type: application/json" \
  -d '{
    "is_completed": true
  }'
```

### 6. Delete a Task
```bash
curl -X DELETE http://localhost:8000/api/123e4567-e89b-12d3-a456-426614174000/tasks/789e4567-e89b-12d3-a456-426614174001
```

## Next Steps
1. Implement authentication layer for secure access
2. Add user registration and login endpoints
3. Enhance validation and error handling
4. Add comprehensive test coverage
5. Implement rate limiting and security measures