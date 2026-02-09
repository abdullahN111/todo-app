# Quickstart Guide: JWT Verification (FastAPI Middleware)

## Prerequisites
- Python 3.11+ installed
- FastAPI 0.100+ project
- BETTER_AUTH_SECRET environment variable configured
- Tokens issued by Better Auth (shared with frontend)

## Installation Steps

1. Install required dependencies (already added to requirements.txt):
```bash
pip install python-jose[cryptography] python-multipart
```

2. The JWT verification middleware is already added to your FastAPI app in `backend/src/main.py`:
```python
from src.auth.middleware import JWTMiddleware

app = FastAPI(title="Todo Backend API", version="1.0.0", lifespan=lifespan)

# Add JWT authentication middleware
app.add_middleware(JWTMiddleware)
```

3. Configure the BETTER_AUTH_SECRET in your environment:
```bash
export BETTER_AUTH_SECRET="your-secret-key-from-better-auth"
```

## Usage Examples

### Protecting an Endpoint
```python
from fastapi import Depends
from src.auth.dependencies import get_current_user

@app.get("/secure-data")
async def get_secure_data(current_user: dict = Depends(get_current_user)):
    return {
        "message": f"Hello {current_user.get('name', 'User')}",
        "user_id": current_user['sub'],
        "data": "This is protected data"
    }
```

### Accessing User Context Directly
```python
from fastapi import Request

@app.get("/profile")
async def get_profile(request: Request):
    if not request.state.user:
        raise HTTPException(status_code=401, detail="Not authenticated")

    return {
        "user_id": request.state.user.get('sub'),
        "email": request.state.user.get('email'),
        "name": request.state.user.get('name')
    }
```

### Defining Public vs Protected Endpoints
```python
from fastapi import FastAPI, Request, Depends
from fastapi.responses import JSONResponse
from src.auth.dependencies import get_current_user

# Public endpoint - no authentication required
@app.get("/public")
async def public_endpoint():
    return {"message": "This is a public endpoint"}

# Protected endpoint - authentication required
@app.get("/protected")
async def protected_endpoint(current_user: dict = Depends(get_current_user)):
    # User context is available through the dependency
    return {"user_id": current_user['sub'], "message": "Access granted"}

# Health check - public endpoint
@app.get("/health")
async def health_check():
    return {"status": "healthy"}
```

## Environment Configuration
Set the following environment variables in your `.env` file:
- `BETTER_AUTH_SECRET`: The secret key used by Better Auth to sign JWTs (shared with frontend)
- `JWT_ALGORITHM`: The algorithm used for signing (defaults to HS256)
- `JWT_EXPIRATION_DELTA`: Token expiration time in seconds (default 86400 = 24 hours)

## Running the Application
1. Set up your environment variables in `.env` file
2. Start your FastAPI application: `uvicorn src.main:app --reload`
3. The middleware will automatically validate JWT tokens in Authorization headers
4. Protected endpoints can access user context through dependencies like `get_current_user`
5. Public endpoints remain accessible without authentication

## Testing the Implementation
Run the authentication tests to verify functionality:
```bash
cd backend
pytest tests/test_auth.py -v
```

The tests will verify:
- JWT verification with valid/invalid/missing/expired tokens
- User context availability in protected endpoints
- Proper rejection of unauthenticated requests to protected endpoints
- Acceptance of authenticated requests to protected endpoints
- Proper functioning of public endpoints without authentication