import pytest
import uuid
from datetime import datetime
from src.models.user import User, UserCreate, UserRead


def test_user_model_creation():
    """Test creating a user model instance"""
    user_data = {
        "username": "testuser",
        "email": "test@example.com"
    }

    user_create = UserCreate(**user_data)
    assert user_create.username == "testuser"
    assert user_create.email == "test@example.com"


def test_user_read_model():
    """Test the UserRead model"""
    user_id = uuid.uuid4()
    created_at = datetime.utcnow()

    user_data = {
        "id": user_id,
        "username": "testuser",
        "email": "test@example.com",
        "created_at": created_at,
        "updated_at": created_at
    }

    user_read = UserRead(**user_data)
    assert user_read.id == user_id
    assert user_read.username == "testuser"
    assert user_read.email == "test@example.com"
    assert user_read.created_at == created_at
    assert user_read.updated_at == created_at


def test_user_model_table_structure():
    """Test that User model has the expected fields"""
    # Check that the table name is set correctly (derived from class name)
    assert hasattr(User, '__tablename__')
    assert User.__tablename__ == 'user'  # SQLModel typically converts class name to lowercase

    # Check that expected fields exist
    assert hasattr(User, 'id')
    assert hasattr(User, 'username')
    assert hasattr(User, 'email')
    assert hasattr(User, 'created_at')
    assert hasattr(User, 'updated_at')