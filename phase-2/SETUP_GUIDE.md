# Setup Guide for Todo Application with Auth-Aware API Client

This guide explains how to set up the complete Todo application with the auth-aware API client that enforces user isolation.

## Backend Setup

### 1. Environment Variables
First, copy the environment variables file and update the values:

```bash
cd backend
cp .env.example .env
```

Then edit the `.env` file with your actual values:
- `DATABASE_URL`: Your PostgreSQL connection string
- `BETTER_AUTH_SECRET`: Generate a strong secret key (at least 32 characters)
- Update other values as needed for your environment

### 2. Install Backend Dependencies
```bash
cd backend
pip install -r requirements.txt
```

### 3. Run Backend Server
```bash
cd backend
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

## Frontend Setup

### 1. Install Frontend Dependencies
```bash
cd frontend
npm install
# Or if using yarn:
# yarn install
```

If you need axios for the auth-aware API client (as implemented in the code):
```bash
cd frontend
npm install axios
```

### 2. Environment Variables for Frontend
Create a `.env.local` file in the frontend directory:

```bash
cd frontend
touch .env.local
```

Add the following content to `.env.local`:
```
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
NEXT_PUBLIC_BETTER_AUTH_URL=http://localhost:8000
```

### 3. Run Frontend Development Server
```bash
cd frontend
npm run dev
```

## Required Dependencies

### Backend Dependencies (already in requirements.txt):
- fastapi==0.104.1
- sqlmodel==0.0.16
- asyncpg==0.29.0
- uvicorn[standard]==0.24.0
- python-dotenv==1.0.0
- pydantic==2.5.0
- pydantic-settings==2.1.0
- alembic==1.13.1
- psycopg2-binary==2.9.9
- pytest==7.4.3
- httpx==0.25.2
- python-jose[cryptography]==3.3.0
- passlib[bcrypt]==1.7.4

### Frontend Dependencies (update package.json as needed):
- next: "^16.0.0"
- react: "^18.2.0"
- react-dom: "^18.2.0"
- typescript: "^5.0.0"
- better-auth: "^1.0.0"
- @better-auth/react: "^1.0.0"
- axios: "^1.6.0" (if using the auth-aware API client implementation)

## Security Configuration

### JWT Secret Generation
To generate a secure JWT secret, you can use Python:

```python
import secrets
print(secrets.token_urlsafe(32))
```

Or use openssl:
```bash
openssl rand -base64 32
```

### Environment Variables Explanation

**Backend (.env):**
- `DATABASE_URL`: Connection string for PostgreSQL database
- `BETTER_AUTH_SECRET`: Secret key for signing JWT tokens (must be at least 32 characters)
- `JWT_ALGORITHM`: Algorithm used for JWT signing (default: HS256)
- `JWT_EXPIRATION_DELTA`: Token expiration time in seconds (default: 86400 = 1 day)
- `ENVIRONMENT`: Development/production environment setting
- `LOG_LEVEL`: Logging verbosity level
- `BETTER_AUTH_URL`: URL for Better Auth service
- `NEXT_PUBLIC_API_BASE_URL`: Base URL for API calls (used by frontend via environment)

**Frontend (.env.local):**
- `NEXT_PUBLIC_API_BASE_URL`: Base URL for API calls from frontend
- `NEXT_PUBLIC_BETTER_AUTH_URL`: Better Auth service URL for frontend

## Running the Application

1. Start the backend server first:
   ```bash
   cd backend
   uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
   ```

2. In a separate terminal, start the frontend:
   ```bash
   cd frontend
   npm run dev
   ```

3. Visit `http://localhost:3000` to access the application

## Testing the Auth-Aware API Client

The auth-aware API client implementation includes:
- Automatic JWT token injection in API requests
- Global 401 response handling
- User-scoped task access
- Session expiration handling
- Secure token storage

API endpoints that enforce user isolation:
- GET /api/{user_id}/tasks/ - Get tasks for specific user
- GET /api/{user_id}/tasks/{task_id} - Get specific task for user
- POST /api/{user_id}/tasks/ - Create task for user
- PUT /api/{user_id}/tasks/{task_id} - Update user's task
- DELETE /api/{user_id}/tasks/{task_id} - Delete user's task
- PATCH /api/{user_id}/tasks/{task_id}/complete - Update task completion

These endpoints validate that the authenticated user matches the user_id in the path parameter to enforce proper user isolation.