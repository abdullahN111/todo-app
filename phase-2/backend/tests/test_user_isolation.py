import pytest
import uuid
from httpx import AsyncClient
from fastapi.testclient import TestClient
from unittest.mock import AsyncMock, patch
from src.main import app
from src.models.task import TaskCreate

pytestmark = pytest.mark.asyncio

async def test_user_can_access_own_tasks():
    """Test that a user can access their own tasks."""
    async with AsyncClient(app=app, base_url="http://test") as ac:
        # Mock current user
        mock_user = {"sub": "user-123", "email": "user@example.com"}

        with patch('src.auth.dependencies.get_current_user', return_value=mock_user):
            # Test getting user's own tasks
            response = await ac.get("/api/user-123/tasks/")
            # This would normally require a real database setup
            # For now, we're just testing the authorization logic
            assert response.status_code in [200, 404]  # 404 if no tasks exist is also valid


async def test_user_cannot_access_other_users_tasks_get_list():
    """Test that a user cannot access another user's task list."""
    async with AsyncClient(app=app, base_url="http://test") as ac:
        # Mock current user as user-123
        mock_user = {"sub": "user-123", "email": "user1@example.com"}

        with patch('src.auth.dependencies.get_current_user', return_value=mock_user):
            # Try to access user-456's tasks
            response = await ac.get("/api/user-456/tasks/")

            # Should return 403 Forbidden
            assert response.status_code == 403
            response_data = response.json()
            assert "Access forbidden" in response_data["detail"]


async def test_user_cannot_access_other_users_specific_task():
    """Test that a user cannot access another user's specific task."""
    async with AsyncClient(app=app, base_url="http://test") as ac:
        # Mock current user as user-123
        mock_user = {"sub": "user-123", "email": "user1@example.com"}

        with patch('src.auth.dependencies.get_current_user', return_value=mock_user):
            # Try to access a specific task for user-456
            response = await ac.get("/api/user-456/tasks/some-task-id")

            # Should return 403 Forbidden
            assert response.status_code == 403
            response_data = response.json()
            assert "Access forbidden" in response_data["detail"]


async def test_user_cannot_create_task_for_another_user():
    """Test that a user cannot create a task for another user."""
    async with AsyncClient(app=app, base_url="http://test") as ac:
        # Mock current user as user-123
        mock_user = {"sub": "user-123", "email": "user1@example.com"}

        task_data = {
            "title": "Test Task",
            "description": "Test Description",
            "is_completed": False
        }

        with patch('src.auth.dependencies.get_current_user', return_value=mock_user):
            # Try to create a task for user-456
            response = await ac.post("/api/user-456/tasks/", json=task_data)

            # Should return 403 Forbidden
            assert response.status_code == 403
            response_data = response.json()
            assert "Access forbidden" in response_data["detail"]


async def test_user_cannot_update_another_users_task():
    """Test that a user cannot update another user's task."""
    async with AsyncClient(app=app, base_url="http://test") as ac:
        # Mock current user as user-123
        mock_user = {"sub": "user-123", "email": "user1@example.com"}

        task_update_data = {
            "title": "Updated Task Title"
        }

        with patch('src.auth.dependencies.get_current_user', return_value=mock_user):
            # Try to update a task for user-456
            response = await ac.put("/api/user-456/tasks/some-task-id", json=task_update_data)

            # Should return 403 Forbidden
            assert response.status_code == 403
            response_data = response.json()
            assert "Access forbidden" in response_data["detail"]


async def test_user_cannot_delete_another_users_task():
    """Test that a user cannot delete another user's task."""
    async with AsyncClient(app=app, base_url="http://test") as ac:
        # Mock current user as user-123
        mock_user = {"sub": "user-123", "email": "user1@example.com"}

        with patch('src.auth.dependencies.get_current_user', return_value=mock_user):
            # Try to delete a task for user-456
            response = await ac.delete("/api/user-456/tasks/some-task-id")

            # Should return 403 Forbidden
            assert response.status_code == 403
            response_data = response.json()
            assert "Access forbidden" in response_data["detail"]


async def test_user_cannot_update_completion_status_for_another_users_task():
    """Test that a user cannot update completion status for another user's task."""
    async with AsyncClient(app=app, base_url="http://test") as ac:
        # Mock current user as user-123
        mock_user = {"sub": "user-123", "email": "user1@example.com"}

        with patch('src.auth.dependencies.get_current_user', return_value=mock_user):
            # Try to update completion status for a task of user-456
            response = await ac.patch("/api/user-456/tasks/some-task-id/complete?is_completed=true")

            # Should return 403 Forbidden
            assert response.status_code == 403
            response_data = response.json()
            assert "Access forbidden" in response_data["detail"]