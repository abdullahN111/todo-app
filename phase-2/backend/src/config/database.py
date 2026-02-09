from sqlmodel import SQLModel
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy.orm import sessionmaker
from src.config.settings import settings
from src.models import task, user  # Import models to register them with SQLModel


# Create the async engine
engine = create_async_engine(
    settings.DATABASE_URL,
    echo=True  # Set to True to see SQL queries in logs
)


# Create async session maker
AsyncSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
    class_=AsyncSession
)


async def init_db():
    """Initialize the database and create tables"""
    async with engine.begin() as conn:
        # Create tables
        await conn.run_sync(SQLModel.metadata.create_all)


async def get_session():
    """Get async session for dependency injection"""
    async with AsyncSessionLocal() as session:
        yield session