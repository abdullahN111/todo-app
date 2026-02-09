from fastapi import Request, HTTPException, status
from typing import Dict, Any


async def get_current_user(request: Request) -> Dict[str, Any]:
    """
    Dependency to get the current authenticated user from request state.

    This function retrieves the authenticated user from the request state,
    which was set by the JWTMiddleware during the request processing.

    Returns:
        Dict[str, Any]: Dictionary containing user information from the JWT payload

    Raises:
        HTTPException: If no authenticated user is found in the request state
    """
    if not hasattr(request.state, 'user') or request.state.user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={
                "error": "Not authenticated",
                "message": "Authentication credentials were not provided or are invalid",
                "path": str(request.url.path),
                "method": request.method
            },
            headers={"WWW-Authenticate": "Bearer"},
        )

    return request.state.user


async def get_current_active_user(request: Request) -> Dict[str, Any]:
    """
    Dependency to get the current active authenticated user.

    This function extends get_current_user by also checking if the user is active.
    Currently, it just verifies that the user is authenticated, but could be extended
    to check for additional user status properties in the future.

    Returns:
        Dict[str, Any]: Dictionary containing user information from the JWT payload

    Raises:
        HTTPException: If no authenticated user is found or user is inactive
    """
    current_user = await get_current_user(request)

    # Additional checks could be added here (e.g., is_active, is_blocked)
    # For now, we just ensure the user exists in the token

    return current_user


def requires_auth():
    """
    Decorator-like function to mark endpoints that require authentication.

    This is a helper function that can be used to indicate that an endpoint
    requires authentication. It doesn't perform any actual authentication,
    but serves as a marker for documentation and potential future use.
    """
    def dependency(request: Request):
        return request.state.user is not None
    return dependency


def create_permission_error(permission: str, user_id: str = None) -> HTTPException:
    """
    Create a standardized permission error for authorization failures.

    Args:
        permission: The permission that was required
        user_id: Optional user ID for logging purposes

    Returns:
        HTTPException: Standardized 403 Forbidden error
    """
    error_detail = {
        "error": "Insufficient permissions",
        "required_permission": permission,
        "message": f"User does not have the required '{permission}' permission to access this resource"
    }

    if user_id:
        error_detail["user_id"] = user_id

    return HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail=error_detail
    )


def create_authentication_error(error_type: str, additional_info: dict = None) -> HTTPException:
    """
    Create a standardized authentication error for auth failures.

    Args:
        error_type: Type of authentication error (e.g., "expired", "invalid", "missing")
        additional_info: Additional context information

    Returns:
        HTTPException: Standardized 401 Unauthorized error
    """
    error_messages = {
        "expired": "Authentication token has expired",
        "invalid": "Invalid authentication token provided",
        "missing": "Authentication credentials were not provided",
        "malformed": "Authentication header format is invalid"
    }

    message = error_messages.get(error_type, "Authentication failed")

    error_detail = {
        "error": "Authentication failed",
        "type": error_type,
        "message": message
    }

    if additional_info:
        error_detail.update(additional_info)

    return HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail=error_detail,
        headers={"WWW-Authenticate": "Bearer"},
    )