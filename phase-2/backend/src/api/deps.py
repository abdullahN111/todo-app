"""
Dependency injection utilities for the API layer.

This module provides common dependencies that can be injected into
route handlers to access shared resources and services.
"""

from typing import AsyncGenerator, Callable, Any
from sqlmodel.ext.asyncio.session import AsyncSession
from fastapi import Depends, Request
from src.config.database import get_session
from src.auth.dependencies import get_current_user


async def get_db_session() -> AsyncGenerator[AsyncSession, None]:
    """
    Get database session from request state.

    This dependency function extracts the database session from the request state,
    which is set by the database middleware during request processing.

    Returns:
        AsyncGenerator[AsyncSession, None]: An asynchronous database session
    """
    async for session in get_session():
        yield session


def require_current_user():
    """
    Create a dependency that requires an authenticated user.

    This function returns a dependency that enforces authentication
    for route handlers. If no authenticated user is present in the
    request state, it raises an HTTP 401 Unauthorized exception.

    Returns:
        Callable: A dependency function that returns the current user
    """
    async def dependency(request: Request):
        # This will raise an HTTPException if no user is authenticated
        current_user = await get_current_user(request)
        return current_user

    return Depends(dependency)


def optional_current_user():
    """
    Create a dependency that optionally returns an authenticated user.

    This function returns a dependency that attempts to get the current
    user from the request state, but doesn't raise an exception if
    no user is authenticated. Instead, it returns None.

    Returns:
        Callable: A dependency function that returns the current user or None
    """
    async def dependency(request: Request):
        # Return the user if authenticated, otherwise None
        return getattr(request.state, 'user', None)

    return Depends(dependency)


def get_current_user_dependency():
    """
    Get the current user dependency function.

    This is a wrapper that returns the get_current_user function
    as a FastAPI dependency.

    Returns:
        Depends: A FastAPI dependency for the current user
    """
    return Depends(get_current_user)


def create_permission_checker(permission: str):
    """
    Create a dependency that checks for a specific permission.

    This function returns a dependency that verifies if the current
    user has a specific permission. If the user doesn't have the
    required permission, it raises an HTTP 403 Forbidden exception.

    Args:
        permission: The permission to check for

    Returns:
        Callable: A dependency function that checks for the permission
    """
    async def dependency(request: Request):
        current_user = await get_current_user(request)

        # Check if the user has the required permission
        user_permissions = current_user.get('permissions', [])
        if permission not in user_permissions:
            from fastapi import HTTPException
            raise HTTPException(
                status_code=403,
                detail=f"Permission '{permission}' required"
            )

        return current_user

    return Depends(dependency)