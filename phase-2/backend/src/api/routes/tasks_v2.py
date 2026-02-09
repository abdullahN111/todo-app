from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlmodel.ext.asyncio.session import AsyncSession
from typing import List
import uuid
import logging

from src.api.deps import get_db_session
from src.auth.dependencies import get_current_user
from src.models.task import Task, TaskCreate, TaskUpdate, TaskRead
from src.api.services.task_service import (
    get_tasks_by_user_id,
    get_task_by_user_and_task_id,
    create_task_for_user,
    update_task_by_user_and_task_id,
    delete_task_by_user_and_task_id,
    update_task_completion_status
)

# Set up logging
logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/{user_id}")


@router.get("/tasks", response_model=List[TaskRead])
async def get_tasks(
    user_id: uuid.UUID,
    current_user: dict = Depends(get_current_user),
    session: AsyncSession = Depends(get_db_session)
):
    """
    Retrieve all tasks for a specific user
    """
    # Verify that the requesting user is the same as the user_id in the path
    # This ensures proper data isolation
    requesting_user_id = current_user.get("sub")
    if str(requesting_user_id) != str(user_id):
        logger.warning(f"Authorization violation: User {requesting_user_id} attempted to access tasks for user {user_id}")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access forbidden: Cannot access another user's tasks"
        )

    tasks = await get_tasks_by_user_id(user_id, session)
    return tasks


@router.get("/{task_id}", response_model=TaskRead)
async def get_task(
    user_id: uuid.UUID,
    task_id: uuid.UUID,
    current_user: dict = Depends(get_current_user),
    session: AsyncSession = Depends(get_db_session)
):
    """
    Retrieve a specific task for a user
    """
    # Verify that the requesting user is the same as the user_id in the path
    # This ensures proper data isolation
    requesting_user_id = current_user.get("sub")
    if str(requesting_user_id) != str(user_id):
        logger.warning(f"Authorization violation: User {requesting_user_id} attempted to access task {task_id} for user {user_id}")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access forbidden: Cannot access another user's tasks"
        )

    task = await get_task_by_user_and_task_id(user_id, task_id, session)

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found for user {user_id}"
        )

    return task


@router.post("/tasks", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
async def create_task(
    user_id: uuid.UUID,
    task: TaskCreate,
    current_user: dict = Depends(get_current_user),
    session: AsyncSession = Depends(get_db_session)
):
    """
    Create a new task for a user
    """
    # Verify that the requesting user is the same as the user_id in the path
    # This ensures proper data isolation
    requesting_user_id = current_user.get("sub")
    if str(requesting_user_id) != str(user_id):
        logger.warning(f"Authorization violation: User {requesting_user_id} attempted to create task for user {user_id}")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access forbidden: Cannot create tasks for another user"
        )

    db_task = await create_task_for_user(user_id, task, session)
    return db_task


@router.put("/{task_id}", response_model=TaskRead)
async def update_task(
    user_id: uuid.UUID,
    task_id: uuid.UUID,
    task_update: TaskUpdate,
    current_user: dict = Depends(get_current_user),
    session: AsyncSession = Depends(get_db_session)
):
    """
    Update an existing task for a user
    """
    # Verify that the requesting user is the same as the user_id in the path
    # This ensures proper data isolation
    requesting_user_id = current_user.get("sub")
    if str(requesting_user_id) != str(user_id):
        logger.warning(f"Authorization violation: User {requesting_user_id} attempted to update task {task_id} for user {user_id}")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access forbidden: Cannot update another user's tasks"
        )

    updated_task = await update_task_by_user_and_task_id(user_id, task_id, task_update, session)

    if not updated_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found for user {user_id}"
        )

    return updated_task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(
    user_id: uuid.UUID,
    task_id: uuid.UUID,
    current_user: dict = Depends(get_current_user),
    session: AsyncSession = Depends(get_db_session)
):
    """
    Delete a specific task for a user
    """
    # Verify that the requesting user is the same as the user_id in the path
    # This ensures proper data isolation
    requesting_user_id = current_user.get("sub")
    if str(requesting_user_id) != str(user_id):
        logger.warning(f"Authorization violation: User {requesting_user_id} attempted to delete task {task_id} for user {user_id}")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access forbidden: Cannot delete another user's tasks"
        )

    deleted = await delete_task_by_user_and_task_id(user_id, task_id, session)

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found for user {user_id}"
        )

    return


@router.patch("/{task_id}/complete", response_model=TaskRead)
async def update_task_completion(
    user_id: uuid.UUID,
    task_id: uuid.UUID,
    current_user: dict = Depends(get_current_user),
    is_completed: bool = Query(..., description="Boolean indicating completion status"),
    session: AsyncSession = Depends(get_db_session)
):
    """
    Update the completion state of a task for a user
    """
    # Verify that the requesting user is the same as the user_id in the path
    # This ensures proper data isolation
    requesting_user_id = current_user.get("sub")
    if str(requesting_user_id) != str(user_id):
        logger.warning(f"Authorization violation: User {requesting_user_id} attempted to update completion status of task {task_id} for user {user_id}")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access forbidden: Cannot update another user's tasks"
        )

    updated_task = await update_task_completion_status(user_id, task_id, is_completed, session)

    if not updated_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task with id {task_id} not found for user {user_id}"
        )

    return updated_task