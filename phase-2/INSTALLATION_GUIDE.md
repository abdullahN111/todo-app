# Complete Installation Guide for Todo Application with User Isolation

This guide provides comprehensive instructions for setting up the complete Todo application with user isolation and auth-aware API client.

## Prerequisites

- Node.js 18+ (for frontend)
- Python 3.11+ (for backend)
- PostgreSQL database (local or cloud)
- npm or yarn package manager

## Backend Setup

### 1. Navigate to Backend Directory
```bash
cd backend
```

### 2. Install Python Dependencies
```bash
pip install -r requirements.txt
```

If you encounter issues with psycopg2, you might need to install additional system dependencies:

For Ubuntu/Debian:
```bash
sudo apt-get install python3-dev libpq-dev
```

For macOS:
```bash
brew install postgresql
```

### 3. Set Up Environment Variables
Copy the example environment file:
```bash
cp .env.example .env
```

Edit the `.env` file with your actual values:

```bash
# Database Configuration
DATABASE_URL="postgresql+asyncpg://username:password@localhost:5432/todo_database_name"

# Security Secrets - GENERATE YOUR OWN SECURE KEYS
BETTER_AUTH_SECRET="generate-a-very-long-random-string-at-least-32-chars-for-security"
JWT_ALGORITHM="HS256"
JWT_EXPIRATION_DELTA="86400"

# Environment
ENVIRONMENT="development"
LOG_LEVEL="info"

# URLs
BETTER_AUTH_URL="http://localhost:8000"
NEXT_PUBLIC_API_BASE_URL="http://localhost:8000"
```

### 4. Generate Secure Secrets

To generate a secure `BETTER_AUTH_SECRET`, run the following Python command:

```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

Or use the provided script:
```bash
python ../generate_secrets.py --length 32
```

### 5. Run the Backend Server
```bash
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

## Frontend Setup

### 1. Navigate to Frontend Directory
```bash
cd frontend
```

### 2. Install Node.js Dependencies
```bash
npm install
```

This will install all required dependencies including:
- Next.js 16+
- React 18+
- Better Auth
- Axios (for the auth-aware API client)
- TypeScript
- Tailwind CSS
- Testing libraries

### 3. Set Up Frontend Environment Variables
Create a `.env.local` file in the frontend directory:

```bash
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
NEXT_PUBLIC_BETTER_AUTH_URL=http://localhost:8000
```

### 4. Run the Frontend Development Server
```bash
npm run dev
```

## Complete Application Flow

### Starting Both Servers

1. **Start Backend First** (in one terminal):
   ```bash
   cd backend
   uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
   ```

2. **Start Frontend** (in another terminal):
   ```bash
   cd frontend
   npm run dev
   ```

3. **Access the Application**:
   - Frontend: `http://localhost:3000`
   - Backend API: `http://localhost:8000`
   - Backend docs: `http://localhost:8000/docs`

## Security Configuration Summary

### Backend Security Features:
- JWT-based authentication with Better Auth
- User data isolation ensuring users can only access their own tasks
- Path parameter validation to match JWT identity
- Database-level filtering by user ownership
- Authorization violation logging

### Frontend Security Features:
- Auth-aware API client with automatic JWT injection
- Global 401 response handling
- Protected route components
- Secure token storage with multiple fallbacks
- Session expiration handling with clear UX feedback

## API Endpoints with User Isolation

The application enforces user isolation through these endpoints:

- `GET /api/{user_id}/tasks/` - Get tasks for specific user (user_id must match JWT)
- `GET /api/{user_id}/tasks/{task_id}` - Get specific task (user_id must match JWT)
- `POST /api/{user_id}/tasks/` - Create task for user (user_id must match JWT)
- `PUT /api/{user_id}/tasks/{task_id}` - Update user's task (user_id must match JWT)
- `DELETE /api/{user_id}/tasks/{task_id}` - Delete user's task (user_id must match JWT)
- `PATCH /api/{user_id}/tasks/{task_id}/complete` - Update completion status (user_id must match JWT)

## Troubleshooting

### Common Issues:

1. **Database Connection Issues**:
   - Ensure PostgreSQL is running
   - Verify your DATABASE_URL is correct
   - Check firewall settings if using cloud database

2. **Authentication Issues**:
   - Make sure BETTER_AUTH_SECRET is at least 32 characters
   - Verify that backend and frontend URLs match
   - Check that CORS is properly configured

3. **Environment Variables Not Loading**:
   - Ensure .env files are in the correct directories
   - Restart servers after changing environment variables

### Security Best Practices:

1. **Never commit secrets to version control**
2. **Use different secrets for development and production**
3. **Regularly rotate secrets in production**
4. **Use HTTPS in production environments**
5. **Implement proper input validation and sanitization**

## Testing the Setup

Once both servers are running:

1. Visit `http://localhost:3000`
2. Register a new account or log in
3. Create and manage tasks
4. Verify that you can only see your own tasks
5. Test the authentication flow by logging out and back in

The system should properly enforce user isolation, meaning one user cannot access another user's tasks.