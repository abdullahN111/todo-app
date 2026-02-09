from sqlmodel.ext.asyncio.session import AsyncSession
from sqlmodel import select
from typing import List, Optional
import uuid
import logging

from src.models.task import Task, TaskCreate, TaskUpdate, TaskRead

# Set up logging
logger = logging.getLogger(__name__)


async def get_tasks_by_user_id(
    user_id: uuid.UUID,
    session: AsyncSession
) -> List[Task]:
    """Retrieve all tasks for a specific user."""
    statement = select(Task).where(Task.user_id == user_id)
    results = await session.execute(statement)
    tasks = results.scalars().all()

    return tasks


async def get_task_by_user_and_task_id(
    user_id: uuid.UUID,
    task_id: uuid.UUID,
    session: AsyncSession
) -> Optional[Task]:
    """Retrieve a specific task for a user by user_id and task_id."""
    statement = select(Task).where(Task.user_id == user_id, Task.id == task_id)
    result = await session.execute(statement)
    task = result.scalar_one_or_none()

    return task


async def create_task_for_user(
    user_id: uuid.UUID,
    task_create: TaskCreate,
    session: AsyncSession
) -> Task:
    """Create a new task for a user."""
    # Create the task object with the user_id from the path
    db_task = Task.model_validate(task_create)
    db_task.user_id = user_id

    session.add(db_task)
    await session.commit()
    await session.refresh(db_task)

    return db_task


async def update_task_by_user_and_task_id(
    user_id: uuid.UUID,
    task_id: uuid.UUID,
    task_update: TaskUpdate,
    session: AsyncSession
) -> Optional[Task]:
    """Update an existing task for a user."""
    statement = select(Task).where(Task.user_id == user_id, Task.id == task_id)
    result = await session.execute(statement)
    db_task = result.scalar_one_or_none()

    if not db_task:
        return None

    # Update the task with provided fields
    update_data = task_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_task, key, value)

    session.add(db_task)
    await session.commit()
    await session.refresh(db_task)

    return db_task


async def delete_task_by_user_and_task_id(
    user_id: uuid.UUID,
    task_id: uuid.UUID,
    session: AsyncSession
) -> bool:
    """Delete a specific task for a user."""
    statement = select(Task).where(Task.user_id == user_id, Task.id == task_id)
    result = await session.execute(statement)
    db_task = result.scalar_one_or_none()

    if not db_task:
        return False

    await session.delete(db_task)
    await session.commit()

    return True


async def update_task_completion_status(
    user_id: uuid.UUID,
    task_id: uuid.UUID,
    is_completed: bool,
    session: AsyncSession
) -> Optional[Task]:
    """Update the completion status of a task for a user."""
    statement = select(Task).where(Task.user_id == user_id, Task.id == task_id)
    result = await session.execute(statement)
    db_task = result.scalar_one_or_none()

    if not db_task:
        return None

    # Update only the completion status
    db_task.is_completed = is_completed

    session.add(db_task)
    await session.commit()
    await session.refresh(db_task)

    return db_task