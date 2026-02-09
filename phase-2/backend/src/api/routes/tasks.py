from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlmodel import select
from typing import List
import uuid

from src.api.deps import get_db_session
from src.models.task import Task, TaskCreate, TaskUpdate, TaskRead

router = APIRouter()


@router.post("/", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
async def create_task(
    task: TaskCreate,
    session: AsyncSession = Depends(get_db_session)
):
    """
    Create a new task (unsecured, trusts user_id from request)
    """
    # Create the task object
    db_task = Task.model_validate(task)

    session.add(db_task)
    await session.commit()
    await session.refresh(db_task)

    return db_task


@router.get("/{task_id}", response_model=TaskRead)
async def get_task(
    task_id: uuid.UUID,
    session: AsyncSession = Depends(get_db_session)
):
    """
    Retrieve a specific task by ID (unsecured, trusts user_id context)
    """
    task = await session.get(Task, task_id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found"
        )
    return task


@router.get("/", response_model=List[TaskRead])
async def get_tasks(
    user_id: uuid.UUID,
    session: AsyncSession = Depends(get_db_session)
):
    """
    Retrieve all tasks for a specific user (unsecured, trusts user_id from query param)
    """
    statement = select(Task).where(Task.user_id == user_id)
    results = await session.exec(statement)
    tasks = results.all()

    return tasks


@router.put("/{task_id}", response_model=TaskRead)
async def update_task(
    task_id: uuid.UUID,
    task_update: TaskUpdate,
    session: AsyncSession = Depends(get_db_session)
):
    """
    Update an existing task (unsecured, trusts user_id context)
    """
    db_task = await session.get(Task, task_id)
    if not db_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found"
        )

    # Update the task with provided fields
    update_data = task_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_task, key, value)

    session.add(db_task)
    await session.commit()
    await session.refresh(db_task)

    return db_task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(
    task_id: uuid.UUID,
    session: AsyncSession = Depends(get_db_session)
):
    """
    Delete a specific task (unsecured, trusts user_id context)
    """
    db_task = await session.get(Task, task_id)
    if not db_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found"
        )

    await session.delete(db_task)
    await session.commit()

    return