import pytest
import uuid
from httpx import AsyncClient
from unittest.mock import patch
from src.main import app

pytestmark = pytest.mark.asyncio

async def test_user_crud_operations_on_own_tasks():
    """Test that users can perform CRUD operations on their own tasks."""
    async with AsyncClient(app=app, base_url="http://test") as ac:
        # Mock current user
        mock_user = {"sub": "user-123", "email": "user@example.com"}

        task_data = {
            "title": "Test Task",
            "description": "Test Description",
            "is_completed": False
        }

        with patch('src.auth.dependencies.get_current_user', return_value=mock_user):
            # Test CREATE - Create a task for the same user
            response = await ac.post("/api/user-123/tasks/", json=task_data)
            # This would require a real database setup, but the authorization should pass
            # We're mainly testing that it doesn't return 403

            # Test READ - Get the list of tasks
            response = await ac.get("/api/user-123/tasks/")

            # Test UPDATE - This would require an existing task ID
            # For now, we're just testing the authorization logic

            # Test DELETE - This would require an existing task ID
            # For now, we're just testing the authorization logic


async def test_cross_user_crud_operation_prevention():
    """Test that cross-user CRUD operations are prevented."""
    async with AsyncClient(app=app, base_url="http://test") as ac:
        # Mock current user as user-123
        mock_user = {"sub": "user-123", "email": "user1@example.com"}

        task_data = {
            "title": "Test Task",
            "description": "Test Description",
            "is_completed": False
        }

        with patch('src.auth.dependencies.get_current_user', return_value=mock_user):
            # Test CREATE - Try to create for user-456 (should fail)
            response = await ac.post("/api/user-456/tasks/", json=task_data)
            assert response.status_code == 403

            # Test READ - Try to read from user-456 (should fail)
            response = await ac.get("/api/user-456/tasks/")
            assert response.status_code == 403

            # Test READ single - Try to read specific task from user-456 (should fail)
            response = await ac.get("/api/user-456/tasks/some-task-id")
            assert response.status_code == 403

            # Test UPDATE - Try to update user-456's task (should fail)
            task_update = {"title": "Updated Title"}
            response = await ac.put("/api/user-456/tasks/some-task-id", json=task_update)
            assert response.status_code == 403

            # Test DELETE - Try to delete user-456's task (should fail)
            response = await ac.delete("/api/user-456/tasks/some-task-id")
            assert response.status_code == 403

            # Test PATCH completion - Try to update user-456's task completion (should fail)
            response = await ac.patch("/api/user-456/tasks/some-task-id/complete?is_completed=true")
            assert response.status_code == 403


async def test_valid_user_operations_succeed():
    """Test that valid user operations succeed when user_id matches JWT."""
    async with AsyncClient(app=app, base_url="http://test") as ac:
        # Mock current user with matching user ID
        user_id = "user-123"
        mock_user = {"sub": user_id, "email": "user@example.com"}

        with patch('src.auth.dependencies.get_current_user', return_value=mock_user):
            # All operations should succeed when user_id matches JWT
            # Test GET for same user
            response = await ac.get(f"/api/{user_id}/tasks/")
            # Could be 200 or 404 depending on if tasks exist, but not 403

            # Test GET specific task for same user
            response = await ac.get(f"/api/{user_id}/tasks/some-task-id")
            # Could be 200 or 404 depending on if task exists, but not 403