from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
import uuid


class TaskCreateRequest(BaseModel):
    """Request model for creating a task"""
    title: str
    description: Optional[str] = None


class TaskUpdateRequest(BaseModel):
    """Request model for updating a task"""
    title: Optional[str] = None
    description: Optional[str] = None
    is_completed: Optional[bool] = None


class TaskStateUpdateRequest(BaseModel):
    """Request model for updating task completion state"""
    is_completed: bool


class TaskResponse(BaseModel):
    """Response model for a task"""
    id: uuid.UUID
    title: str
    description: Optional[str]
    is_completed: bool
    user_id: uuid.UUID
    created_at: datetime
    updated_at: datetime


class TaskListResponse(BaseModel):
    """Response model for a list of tasks"""
    tasks: List[TaskResponse]