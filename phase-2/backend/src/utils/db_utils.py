from sqlmodel import SQLModel
from sqlalchemy.exc import IntegrityError
from typing import Any, Dict, Optional
import uuid
from datetime import datetime


def generate_uuid() -> str:
    """Generate a UUID string"""
    return str(uuid.uuid4())


def validate_datetime(dt: datetime) -> datetime:
    """Validate and return a datetime object"""
    if dt.tzinfo is None:
        # Assume UTC if no timezone info
        import pytz
        dt = pytz.UTC.localize(dt)
    return dt


async def handle_db_error(error: Exception, context: str = "Database operation"):
    """Handle database errors with proper logging and response"""
    if isinstance(error, IntegrityError):
        raise ValueError(f"Integrity error during {context}: {str(error)}")
    else:
        raise RuntimeError(f"Unexpected error during {context}: {str(error)}")


def create_response_data(model_instance: SQLModel) -> Dict[str, Any]:
    """Create a response dictionary from a model instance"""
    data = model_instance.dict()
    # Convert UUID objects to strings if needed
    for key, value in data.items():
        if isinstance(value, uuid.UUID):
            data[key] = str(value)
    return data