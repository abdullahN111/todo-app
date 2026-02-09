# Quickstart Guide: Backend Foundation

## Prerequisites
- Python 3.11+
- pip package manager
- Neon PostgreSQL account with connection string
- Environment where you can run Python applications

## Setup Instructions

### 1. Clone and Navigate to Project
```bash
git clone <repository-url>
cd hackathon-2/phase-2
```

### 2. Create Backend Directory
```bash
mkdir backend
cd backend
```

### 3. Set Up Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 4. Install Dependencies
```bash
pip install fastapi sqlmodel asyncpg uvicorn python-dotenv
```

### 5. Create Project Structure
```bash
mkdir -p src/{config,models,api/routes,utils}
```

### 6. Environment Configuration
Create a `.env` file in the backend directory:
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

## Testing the API

### 1. Check Health Status
```bash
curl http://localhost:8000/health
```

### 2. Create a Task
```bash
curl -X POST http://localhost:8000/tasks \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Sample Task",
    "description": "This is a sample task",
    "user_id": "123e4567-e89b-12d3-a456-426614174000"
  }'
```

### 3. Retrieve All Tasks for a User
```bash
curl "http://localhost:8000/tasks?user_id=123e4567-e89b-12d3-a456-426614174000"
```

## Next Steps
1. Implement authentication layer for secure access
2. Add user registration and login endpoints
3. Enhance validation and error handling
4. Add comprehensive test coverage