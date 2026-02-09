import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.pool import StaticPool
from sqlmodel import SQLModel, Session
from src.main import app
from src.config.database import engine as original_engine
from unittest.mock import AsyncMock


@pytest.fixture(scope="module")
def client():
    """Create a test client for the FastAPI app"""
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture(autouse=True)
def mock_db_operations():
    """Mock database operations for testing"""
    import src.api.deps
    import src.config.database

    # Store original functions
    original_get_session = src.config.database.get_session
    original_init_db = src.config.database.init_db

    # Create mocks
    src.config.database.get_session = AsyncMock()
    src.config.database.init_db = AsyncMock()

    yield

    # Restore original functions
    src.config.database.get_session = original_get_session
    src.config.database.init_db = original_init_db