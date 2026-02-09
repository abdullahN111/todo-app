import pytest
import uuid
from datetime import datetime
from src.models.task import Task, TaskCreate, TaskUpdate, TaskRead


def test_task_model_creation():
    """Test creating a task model instance"""
    user_id = uuid.uuid4()
    task_data = {
        "title": "Test Task",
        "description": "This is a test task",
        "user_id": user_id
    }

    task_create = TaskCreate(**task_data)
    assert task_create.title == "Test Task"
    assert task_create.description == "This is a test task"
    assert task_create.user_id == user_id
    assert task_create.is_completed is False  # Default value


def test_task_read_model():
    """Test the TaskRead model"""
    task_id = uuid.uuid4()
    user_id = uuid.uuid4()
    created_at = datetime.utcnow()

    task_data = {
        "id": task_id,
        "title": "Test Task",
        "description": "This is a test task",
        "is_completed": False,
        "user_id": user_id,
        "created_at": created_at,
        "updated_at": created_at
    }

    task_read = TaskRead(**task_data)
    assert task_read.id == task_id
    assert task_read.title == "Test Task"
    assert task_read.description == "This is a test task"
    assert task_read.is_completed is False
    assert task_read.user_id == user_id
    assert task_read.created_at == created_at
    assert task_read.updated_at == created_at


def test_task_update_model():
    """Test the TaskUpdate model with partial updates"""
    user_id = uuid.uuid4()

    # Test partial updates
    task_update = TaskUpdate(title="Updated Title")
    assert task_update.title == "Updated Title"
    assert task_update.description is None
    assert task_update.is_completed is None
    assert task_update.user_id is None

    # Test multiple field updates
    task_update = TaskUpdate(
        title="Updated Title",
        is_completed=True,
        description="Updated description"
    )
    assert task_update.title == "Updated Title"
    assert task_update.description == "Updated description"
    assert task_update.is_completed is True
    assert task_update.user_id is None


def test_task_model_table_structure():
    """Test that Task model has the expected fields"""
    assert hasattr(Task, '__tablename__')
    assert Task.__tablename__ == 'task'

    # Check that expected fields exist
    assert hasattr(Task, 'id')
    assert hasattr(Task, 'title')
    assert hasattr(Task, 'description')
    assert hasattr(Task, 'is_completed')
    assert hasattr(Task, 'user_id')
    assert hasattr(Task, 'created_at')
    assert hasattr(Task, 'updated_at')


def test_task_title_validation():
    """Test task title validation (length constraints)"""
    user_id = uuid.uuid4()

    # Test minimum length (should fail if empty)
    with pytest.raises(ValueError):
        TaskCreate(title="", user_id=user_id)

    # Test maximum length (should fail if too long)
    long_title = "t" * 201  # 201 characters, exceeding 200
    with pytest.raises(ValueError):
        TaskCreate(title=long_title, user_id=user_id)

    # Test valid length
    valid_title = "t" * 200  # Exactly 200 characters
    task = TaskCreate(title=valid_title, user_id=user_id)
    assert task.title == valid_title