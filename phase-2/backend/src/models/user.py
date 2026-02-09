from sqlmodel import SQLModel, Field, Relationship
from typing import TYPE_CHECKING, Optional, List
from datetime import datetime
import uuid

if TYPE_CHECKING:
    from .task import Task


class UserBase(SQLModel):
    username: str = Field(sa_column_kwargs={"unique": True, "index": True})
    email: str = Field(sa_column_kwargs={"unique": True, "index": True})


class UserCreate(UserBase):
    password: str  # Password field for registration


class User(UserBase, table=True):
    id: Optional[uuid.UUID] = Field(default_factory=uuid.uuid4, primary_key=True)
    hashed_password: str = Field()  # Store hashed password
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow,
                                sa_column_kwargs={"onupdate": datetime.utcnow})

    # Relationship to tasks
    tasks: List["Task"] = Relationship(back_populates="owner")


class UserRead(UserBase):
    id: uuid.UUID
    created_at: datetime
    updated_at: datetime