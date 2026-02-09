# Quickstart: Enforcing User Isolation

## Overview
This guide explains how to implement and test user isolation in the Todo application to ensure users can only access their own tasks.

## Implementation Steps

### 1. Update Task Model
First, update the Task model to include a `user_id` field for ownership tracking:

```python
# In backend/src/models/task_model.py
from sqlmodel import SQLModel, Field, select
from datetime import datetime
import uuid

class TaskBase(SQLModel):
    title: str = Field(nullable=False)
    description: str = Field(default="")
    completed: bool = Field(default=False)
    user_id: uuid.UUID = Field(
        nullable=False,
        description="ID of the user who owns this task"
    )
    created_at: datetime = Field(default=datetime.utcnow())
    updated_at: datetime = Field(default=datetime.utcnow())

class Task(TaskBase, table=True):
    __tablename__ = "tasks"

    id: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        primary_key=True,
        nullable=False
    )
```

### 2. Update Task Service
Modify the task service to filter queries by user ownership:

```python
# In backend/src/services/task_service.py
from sqlmodel import select
from typing import List
from backend.src.models.task_model import Task
from backend.src.database import SessionDep

async def get_user_tasks(session: SessionDep, user_id: uuid.UUID) -> List[Task]:
    """Retrieve all tasks owned by the specified user."""
    statement = select(Task).where(Task.user_id == user_id)
    tasks = await session.exec(statement)
    return tasks.all()

async def get_user_task_by_id(session: SessionDep, task_id: uuid.UUID, user_id: uuid.UUID) -> Task | None:
    """Retrieve a specific task if it belongs to the user."""
    statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
    task = await session.exec(statement)
    return task.first()

async def create_user_task(session: SessionDep, task_data: TaskCreate, user_id: uuid.UUID) -> Task:
    """Create a task owned by the specified user."""
    task = Task(**task_data.dict(), user_id=user_id)
    session.add(task)
    await session.commit()
    await session.refresh(task)
    return task

async def update_user_task(session: SessionDep, task_id: uuid.UUID, task_data: TaskUpdate, user_id: uuid.UUID) -> Task | None:
    """Update a task if it belongs to the user."""
    statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
    task = await session.exec(statement)
    task = task.first()

    if not task:
        return None

    for key, value in task_data.dict(exclude_unset=True).items():
        setattr(task, key, value)

    task.updated_at = datetime.utcnow()
    await session.commit()
    await session.refresh(task)
    return task

async def delete_user_task(session: SessionDep, task_id: uuid.UUID, user_id: uuid.UUID) -> bool:
    """Delete a task if it belongs to the user."""
    statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
    task = await session.exec(statement)
    task = task.first()

    if not task:
        return False

    await session.delete(task)
    await session.commit()
    return True
```

### 3. Update API Routes
Update the task endpoints to enforce user isolation:

```python
# In backend/src/api/routes/tasks.py
from fastapi import APIRouter, Depends, HTTPException
from backend.src.auth.dependencies import get_current_user
from backend.src.services.task_service import (
    get_user_tasks, get_user_task_by_id, create_user_task,
    update_user_task, delete_user_task
)
from backend.src.models.task_model import TaskCreate, TaskUpdate, TaskResponse

router = APIRouter(prefix="/users/{user_id}/tasks", tags=["tasks"])

@router.get("/", response_model=List[TaskResponse])
async def read_user_tasks(
    user_id: uuid.UUID,
    current_user: dict = Depends(get_current_user),
    session: SessionDep = Depends(get_db)
):
    # Verify the user_id in the path matches the authenticated user
    if str(current_user["id"]) != str(user_id):
        raise HTTPException(status_code=403, detail="Access forbidden")

    tasks = await get_user_tasks(session, user_id)
    return tasks

@router.get("/{task_id}", response_model=TaskResponse)
async def read_user_task(
    user_id: uuid.UUID,
    task_id: uuid.UUID,
    current_user: dict = Depends(get_current_user),
    session: SessionDep = Depends(get_db)
):
    # Verify the user_id in the path matches the authenticated user
    if str(current_user["id"]) != str(user_id):
        raise HTTPException(status_code=403, detail="Access forbidden")

    task = await get_user_task_by_id(session, task_id, user_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    return task

@router.post("/", response_model=TaskResponse)
async def create_user_task_endpoint(
    user_id: uuid.UUID,
    task_data: TaskCreate,
    current_user: dict = Depends(get_current_user),
    session: SessionDep = Depends(get_db)
):
    # Verify the user_id in the path matches the authenticated user
    if str(current_user["id"]) != str(user_id):
        raise HTTPException(status_code=403, detail="Access forbidden")

    task = await create_user_task(session, task_data, user_id)
    return task

@router.put("/{task_id}", response_model=TaskResponse)
async def update_user_task_endpoint(
    user_id: uuid.UUID,
    task_id: uuid.UUID,
    task_data: TaskUpdate,
    current_user: dict = Depends(get_current_user),
    session: SessionDep = Depends(get_db)
):
    # Verify the user_id in the path matches the authenticated user
    if str(current_user["id"]) != str(user_id):
        raise HTTPException(status_code=403, detail="Access forbidden")

    task = await update_user_task(session, task_id, task_data, user_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    return task

@router.delete("/{task_id}")
async def delete_user_task_endpoint(
    user_id: uuid.UUID,
    task_id: uuid.UUID,
    current_user: dict = Depends(get_current_user),
    session: SessionDep = Depends(get_db)
):
    # Verify the user_id in the path matches the authenticated user
    if str(current_user["id"]) != str(user_id):
        raise HTTPException(status_code=403, detail="Access forbidden")

    deleted = await delete_user_task(session, task_id, user_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Task not found")

    return {"message": "Task deleted successfully"}
```

### 4. Add Dependency for Path Parameter Validation
Create a helper dependency to validate user_id path parameter:

```python
# In backend/src/api/deps.py
from fastapi import Depends, HTTPException
from uuid import UUID

async def validate_user_path_param(
    user_id: UUID,
    current_user: dict = Depends(get_current_user)
) -> UUID:
    """
    Validates that the user_id path parameter matches the authenticated user's ID.
    This enforces FR-001: System MUST match authenticated JWT user identity with `user_id` path parameters.
    """
    if str(current_user["id"]) != str(user_id):
        raise HTTPException(status_code=403, detail="Access forbidden")
    return user_id
```

## Testing the Implementation

### Manual Testing
1. Authenticate as User A and create some tasks
2. Attempt to access User A's tasks with User A's token (should succeed)
3. Authenticate as User B and attempt to access User A's tasks (should fail with 403/404)
4. Authenticate as User A and attempt to create a task with User B's ID in the path (should fail with 403)

### Automated Testing
Create tests to verify the user isolation:

```python
# In backend/tests/test_task_isolation.py
import pytest
from httpx import AsyncClient
from uuid import uuid4

@pytest.mark.asyncio
async def test_user_cannot_access_other_users_tasks():
    """Test that a user cannot access tasks belonging to another user."""
    async with AsyncClient(app=app, base_url="http://testserver") as ac:
        # Authenticate as User A
        response = await ac.post("/auth/login", json={"email": "user_a@example.com", "password": "password"})
        token_a = response.json()["token"]

        # Authenticate as User B
        response = await ac.post("/auth/login", json={"email": "user_b@example.com", "password": "password"})
        token_b = response.json()["token"]

        # User A creates a task
        headers_a = {"Authorization": f"Bearer {token_a}"}
        response = await ac.post("/users/user_a_id/tasks/", json={"title": "User A's task"}, headers=headers_a)
        task_id = response.json()["id"]

        # User B attempts to access User A's task
        headers_b = {"Authorization": f"Bearer {token_b}"}
        response = await ac.get(f"/users/user_a_id/tasks/{task_id}", headers=headers_b)

        # Should return 403 or 404, not the task data
        assert response.status_code in [403, 404]

@pytest.mark.asyncio
async def test_user_can_access_own_tasks():
    """Test that a user can access their own tasks."""
    async with AsyncClient(app=app, base_url="http://testserver") as ac:
        # Authenticate as User A
        response = await ac.post("/auth/login", json={"email": "user_a@example.com", "password": "password"})
        token = response.json()["token"]

        # User A creates a task
        headers = {"Authorization": f"Bearer {token}"}
        response = await ac.post("/users/user_a_id/tasks/", json={"title": "User A's task"}, headers=headers)
        task_id = response.json()["id"]
        user_id = response.json()["user_id"]

        # User A accesses their own task
        response = await ac.get(f"/users/{user_id}/tasks/{task_id}", headers=headers)

        # Should return the task successfully
        assert response.status_code == 200
        assert response.json()["id"] == task_id
```

## Security Verification
- All database queries filter by user_id to prevent cross-user access
- Path parameters are validated against JWT identity to prevent bypass
- Proper error codes (403/404) are returned to prevent information leakage
- Ownership is verified before any state-changing operations