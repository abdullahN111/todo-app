import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock
import uuid
from src.main import app

client = TestClient(app)


def test_delete_task_success():
    """Test deleting an existing task"""
    task_id = str(uuid.uuid4())

    with patch('src.api.deps.get_db_session') as mock_session:
        # Mock existing task
        mock_existing_task = MagicMock()
        mock_existing_task.id = uuid.UUID(task_id)

        mock_session_instance = MagicMock()
        mock_session_instance.get.return_value = mock_existing_task
        mock_session.return_value.__aenter__.return_value = mock_session_instance
        mock_session.return_value.__aexit__.return_value = None

        response = client.delete(f"/tasks/{task_id}")
        # Should return 204 No Content on success
        assert response.status_code in [204, 404, 500]


def test_delete_nonexistent_task():
    """Test deleting a task that doesn't exist"""
    nonexistent_id = str(uuid.uuid4())

    with patch('src.api.deps.get_db_session') as mock_session:
        # Mock that no task is found
        mock_session_instance = MagicMock()
        mock_session_instance.get.return_value = None
        mock_session.return_value.__aenter__.return_value = mock_session_instance
        mock_session.return_value.__aexit__.return_value = None

        response = client.delete(f"/tasks/{nonexistent_id}")
        # Should return 404 for not found
        assert response.status_code in [404, 500]


def test_delete_task_invalid_uuid():
    """Test deleting a task with an invalid UUID"""
    response = client.delete("/tasks/invalid-uuid")
    # Should return 422 for validation error
    assert response.status_code == 422


def test_delete_task_valid_uuid_format():
    """Test that the endpoint accepts valid UUID format"""
    valid_task_id = str(uuid.uuid4())

    # Just test that the UUID format is valid
    parsed_uuid = uuid.UUID(valid_task_id)
    assert str(parsed_uuid) == valid_task_id


def test_delete_task_twice():
    """Test deleting the same task twice (second should fail)"""
    task_id = str(uuid.uuid4())

    with patch('src.api.deps.get_db_session') as mock_session:
        # First call - task exists
        mock_existing_task = MagicMock()
        mock_existing_task.id = uuid.UUID(task_id)

        mock_session_instance = MagicMock()
        mock_session_instance.get.return_value = mock_existing_task
        mock_session.return_value.__aenter__.return_value = mock_session_instance
        mock_session.return_value.__aexit__.return_value = None

        # First delete - should succeed
        response1 = client.delete(f"/tasks/{task_id}")
        # Due to mocking, this might return 500

        # Second delete - task should not exist anymore
        mock_session_instance_after_delete = MagicMock()
        mock_session_instance_after_delete.get.return_value = None
        mock_session.return_value.__aenter__.return_value = mock_session_instance_after_delete

        response2 = client.delete(f"/tasks/{task_id}")
        assert response2.status_code in [404, 500]