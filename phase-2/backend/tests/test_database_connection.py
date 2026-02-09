import pytest
from sqlmodel.ext.asyncio.session import AsyncSession
from src.config.database import engine
from sqlalchemy import text


@pytest.mark.asyncio
async def test_database_connection():
    """Test that we can connect to the database"""
    async with engine.begin() as conn:
        # Try a simple query to test the connection
        result = await conn.execute(text("SELECT 1"))
        row = result.fetchone()
        assert row is not None
        assert row[0] == 1


@pytest.mark.asyncio
async def test_session_creation():
    """Test that we can create a database session"""
    async with AsyncSession(engine) as session:
        assert session is not None
        # Test that we can execute a simple query in the session
        result = await session.exec(text("SELECT 1"))
        row = result.one_or_none()
        assert row is not None
        assert row == 1