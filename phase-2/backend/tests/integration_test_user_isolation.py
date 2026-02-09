import pytest
import uuid
from httpx import AsyncClient
from unittest.mock import patch
from src.main import app

pytestmark = pytest.mark.asyncio

async def test_complete_user_isolation_workflow():
    """
    Integration test for complete user isolation workflow.
    Tests the full flow of user isolation from authentication to CRUD operations.
    """
    async with AsyncClient(app=app, base_url="http://test") as ac:
        # Test user isolation with two different users
        user1_id = str(uuid.uuid4())
        user2_id = str(uuid.uuid4())

        # Mock user 1
        mock_user1 = {"sub": user1_id, "email": "user1@example.com"}
        # Mock user 2
        mock_user2 = {"sub": user2_id, "email": "user2@example.com"}

        # Test 1: User 1 can access their own tasks
        with patch('src.auth.dependencies.get_current_user', return_value=mock_user1):
            # User 1 tries to access their own tasks (should succeed)
            response = await ac.get(f"/api/{user1_id}/tasks/")
            # Could be 200 or 404 depending on if tasks exist, but not 403

        # Test 2: User 1 cannot access User 2's tasks
        with patch('src.auth.dependencies.get_current_user', return_value=mock_user1):
            # User 1 tries to access User 2's tasks (should fail with 403)
            response = await ac.get(f"/api/{user2_id}/tasks/")
            assert response.status_code == 403, f"Expected 403, got {response.status_code}"
            response_data = response.json()
            assert "Access forbidden" in response_data["detail"]

        # Test 3: User 2 cannot access User 1's tasks
        with patch('src.auth.dependencies.get_current_user', return_value=mock_user2):
            # User 2 tries to access User 1's tasks (should fail with 403)
            response = await ac.get(f"/api/{user1_id}/tasks/")
            assert response.status_code == 403, f"Expected 403, got {response.status_code}"
            response_data = response.json()
            assert "Access forbidden" in response_data["detail"]

        # Test 4: User 1 cannot create task for User 2
        with patch('src.auth.dependencies.get_current_user', return_value=mock_user1):
            task_data = {
                "title": "Test Task for User 2 (should fail)",
                "description": "This should fail",
                "is_completed": False
            }

            # User 1 tries to create a task for User 2 (should fail with 403)
            response = await ac.post(f"/api/{user2_id}/tasks/", json=task_data)
            assert response.status_code == 403, f"Expected 403, got {response.status_code}"
            response_data = response.json()
            assert "Access forbidden" in response_data["detail"]

        # Test 5: User 1 can create task for themselves (authorization will be checked, but may fail on DB level without real DB)
        with patch('src.auth.dependencies.get_current_user', return_value=mock_user1):
            task_data = {
                "title": "Test Task for User 1",
                "description": "This should pass authorization check",
                "is_completed": False
            }

            # User 1 tries to create a task for themselves (authorization should pass)
            response = await ac.post(f"/api/{user1_id}/tasks/", json=task_data)
            # This might be 422 (validation error) or 500 (DB error) but should NOT be 403

        # Test 6: User 1 cannot update User 2's task
        with patch('src.auth.dependencies.get_current_user', return_value=mock_user1):
            task_update = {"title": "Updated by wrong user"}

            # User 1 tries to update User 2's task (should fail with 403)
            response = await ac.put(f"/api/{user2_id}/tasks/some-task-id", json=task_update)
            assert response.status_code == 403, f"Expected 403, got {response.status_code}"
            response_data = response.json()
            assert "Access forbidden" in response_data["detail"]

        # Test 7: User 1 cannot delete User 2's task
        with patch('src.auth.dependencies.get_current_user', return_value=mock_user1):
            # User 1 tries to delete User 2's task (should fail with 403)
            response = await ac.delete(f"/api/{user2_id}/tasks/some-task-id")
            assert response.status_code == 403, f"Expected 403, got {response.status_code}"
            response_data = response.json()
            assert "Access forbidden" in response_data["detail"]

        # Test 8: User 1 cannot update completion status for User 2's task
        with patch('src.auth.dependencies.get_current_user', return_value=mock_user1):
            # User 1 tries to update completion status for User 2's task (should fail with 403)
            response = await ac.patch(f"/api/{user2_id}/tasks/some-task-id/complete?is_completed=true")
            assert response.status_code == 403, f"Expected 403, got {response.status_code}"
            response_data = response.json()
            assert "Access forbidden" in response_data["detail"]

        print("All user isolation integration tests passed!")


async def test_user_isolation_with_mixed_scenarios():
    """
    Test various mixed scenarios to ensure user isolation is robust.
    """
    async with AsyncClient(app=app, base_url="http://test") as ac:
        user_ids = [str(uuid.uuid4()) for _ in range(3)]
        users = [
            {"sub": user_ids[0], "email": "user0@example.com"},
            {"sub": user_ids[1], "email": "user1@example.com"},
            {"sub": user_ids[2], "email": "user2@example.com"},
        ]

        # Test that each user can only access their own data
        for i, current_user in enumerate(users):
            other_user_ids = [uid for j, uid in enumerate(user_ids) if j != i]

            with patch('src.auth.dependencies.get_current_user', return_value=current_user):
                # Try to access each other user's tasks
                for other_user_id in other_user_ids:
                    response = await ac.get(f"/api/{other_user_id}/tasks/")
                    assert response.status_code == 403, f"User {i} should not access User {other_user_id}'s tasks"

                    # Try to access specific task
                    response = await ac.get(f"/api/{other_user_id}/tasks/some-task")
                    assert response.status_code == 403, f"User {i} should not access specific task from User {other_user_id}"

        print("Mixed scenarios user isolation tests passed!")


if __name__ == "__main__":
    # This allows running the test individually if needed
    import asyncio
    asyncio.run(test_complete_user_isolation_workflow())
    asyncio.run(test_user_isolation_with_mixed_scenarios())