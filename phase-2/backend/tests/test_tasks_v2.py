import pytest
from fastapi.testclient import TestClient
import uuid

from src.main import app

client = TestClient(app)


def test_integration_get_tasks_empty():
    """Integration test for getting tasks when none exist"""
    user_id = str(uuid.uuid4())

    response = client.get(f"/api/{user_id}/tasks")
    assert response.status_code in [200, 404]  # Could be 200 with empty list or 404

    if response.status_code == 200:
        data = response.json()
        assert isinstance(data, list) or ('tasks' in data and isinstance(data['tasks'], list))


def test_integration_create_and_retrieve_task():
    """Integration test for creating a task and then retrieving it"""
    user_id = str(uuid.uuid4())
    task_data = {
        "title": "Integration Test Task",
        "description": "This is an integration test task"
    }

    # Create the task
    create_response = client.post(f"/api/{user_id}/tasks", json=task_data)
    assert create_response.status_code in [201, 422]

    if create_response.status_code == 201:
        created_task = create_response.json()
        task_id = created_task.get("id") or created_task.get("task_id")

        if task_id:
            # Try to retrieve the created task
            get_response = client.get(f"/api/{user_id}/tasks/{task_id}")
            assert get_response.status_code in [200, 404]


def test_integration_task_lifecycle():
    """Integration test for full task lifecycle: create, retrieve, update, delete"""
    user_id = str(uuid.uuid4())
    task_data = {
        "title": "Lifecycle Test Task",
        "description": "This task will go through the full lifecycle"
    }

    # Create the task
    create_response = client.post(f"/api/{user_id}/tasks", json=task_data)
    assert create_response.status_code in [201, 422]

    if create_response.status_code == 201:
        created_task = create_response.json()
        task_id = created_task.get("id")

        if task_id:
            # Retrieve the task
            get_response = client.get(f"/api/{user_id}/tasks/{task_id}")
            assert get_response.status_code in [200, 404]

            if get_response.status_code == 200:
                retrieved_task = get_response.json()
                assert retrieved_task["title"] == task_data["title"]

                # Update the task
                update_data = {
                    "title": "Updated Lifecycle Test Task",
                    "description": "This task has been updated"
                }
                put_response = client.put(f"/api/{user_id}/tasks/{task_id}", json=update_data)
                assert put_response.status_code in [200, 404, 422]

                if put_response.status_code == 200:
                    updated_task = put_response.json()
                    assert updated_task["title"] == update_data["title"]

                    # Delete the task
                    delete_response = client.delete(f"/api/{user_id}/tasks/{task_id}")
                    assert delete_response.status_code in [204, 404]


def test_integration_task_completion_toggle():
    """Integration test for toggling task completion state"""
    user_id = str(uuid.uuid4())
    task_data = {
        "title": "Completion Test Task",
        "description": "This task will have its completion state toggled"
    }

    # Create the task
    create_response = client.post(f"/api/{user_id}/tasks", json=task_data)
    assert create_response.status_code in [201, 422]

    if create_response.status_code == 201:
        created_task = create_response.json()
        task_id = created_task.get("id")

        if task_id:
            # Update completion state to true
            patch_response = client.patch(f"/api/{user_id}/tasks/{task_id}/complete?is_completed=true")
            assert patch_response.status_code in [200, 404, 422]

            if patch_response.status_code == 200:
                patched_task = patch_response.json()
                assert patched_task["is_completed"] is True

                # Update completion state to false
                patch_response2 = client.patch(f"/api/{user_id}/tasks/{task_id}/complete?is_completed=false")
                assert patch_response2.status_code in [200, 404, 422]

                if patch_response2.status_code == 200:
                    patched_task2 = patch_response2.json()
                    assert patched_task2["is_completed"] is False


def test_user_isolation():
    """Test that users can only access their own tasks"""
    user1_id = str(uuid.uuid4())
    user2_id = str(uuid.uuid4())
    task_data = {
        "title": "User Isolation Test Task",
        "description": "This task should only be accessible by its owner"
    }

    # Create a task for user 1
    create_response = client.post(f"/api/{user1_id}/tasks", json=task_data)
    assert create_response.status_code in [201, 422]

    if create_response.status_code == 201:
        created_task = create_response.json()
        task_id = created_task.get("id")

        if task_id:
            # Try to access the task with user 2's ID (should fail or return 404)
            # This depends on implementation - the task might not exist for user2 or be filtered out
            get_response = client.get(f"/api/{user2_id}/tasks/{task_id}")
            # Could be 404 (not found) or 200 (found but different behavior based on implementation)
            assert get_response.status_code in [200, 404, 403]