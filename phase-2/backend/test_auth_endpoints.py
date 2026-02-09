import asyncio
import httpx
from src.main import app
from fastapi.testclient import TestClient

def test_with_test_client():
    """Test the endpoints using FastAPI's TestClient to see internal errors"""
    print("Testing with TestClient...")
    client = TestClient(app)

    # Test the health endpoint first
    print("Testing health endpoint...")
    try:
        response = client.get("/")
        print(f"Root endpoint: {response.status_code} - {response.json()}")
    except Exception as e:
        print(f"Root endpoint error: {e}")

    try:
        response = client.get("/health")
        print(f"Health endpoint: {response.status_code} - {response.json()}")
    except Exception as e:
        print(f"Health endpoint error: {e}")

    # Test auth endpoints
    print("Testing auth endpoints...")
    try:
        response = client.post("/auth/register",
                              data={"username": "testuser", "email": "test@example.com", "password": "testpassword123"})
        print(f"Register endpoint: {response.status_code} - {response.json()}")
    except Exception as e:
        print(f"Register endpoint error: {e}")
        import traceback
        traceback.print_exc()

def test_login():
    """Test the login endpoint"""
    print("Testing login endpoint...")
    client = TestClient(app)

    try:
        response = client.post("/auth/login",
                              data={"email": "test@example.com", "password": "testpassword123"})
        print(f"Login endpoint: {response.status_code} - {response.json()}")
    except Exception as e:
        print(f"Login endpoint error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_with_test_client()
    test_login()