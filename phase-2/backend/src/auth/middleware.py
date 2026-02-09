import logging
from typing import Optional
from fastapi import Request
from jose import JWTError, jwt
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import Response
from src.config.settings import settings


logger = logging.getLogger(__name__)


class JWTMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        # Define paths that should be excluded from JWT authentication
        excluded_paths = [
            "/auth/register",
            "/auth/login",
            "/health",
            "/docs",
            "/openapi.json",
            "/redoc",
            "/",
            "/public/info"
        ]

        # Check if the current path should be excluded from authentication
        if request.url.path in excluded_paths or request.url.path.startswith("/docs/") or request.url.path.startswith("/static/"):
            # Skip JWT validation for excluded paths
            request.state.user = None
            request.state.is_authenticated = False
            response = await call_next(request)
            return response

        # Extract token from Authorization header for protected paths
        authorization: str = request.headers.get("Authorization")
        token: Optional[str] = None

        if authorization:
            try:
                # Extract the token from "Bearer <token>" format
                parts = authorization.split(" ", 1)
                if len(parts) != 2:
                    # Invalid format: not "Bearer <token>"
                    request.state.user = None
                    request.state.is_authenticated = False
                    logger.warning(f"Invalid authorization header format for request: {request.method} {request.url.path}")
                    response = await call_next(request)
                    return response

                scheme, credentials = parts
                if scheme.lower() != "bearer":
                    # Invalid scheme: not "Bearer"
                    request.state.user = None
                    request.state.is_authenticated = False
                    logger.warning(f"Invalid authorization scheme '{scheme}' for request: {request.method} {request.url.path}")
                    response = await call_next(request)
                    return response

                token = credentials
            except Exception:
                # If header format is invalid, continue without authentication
                request.state.user = None
                request.state.is_authenticated = False
                logger.warning(f"Invalid authorization header format for request: {request.method} {request.url.path}")
                response = await call_next(request)
                return response

        if token:
            # Verify the JWT token with enhanced security checks
            try:
                # Decode the JWT using the secret from settings
                payload = jwt.decode(
                    token,
                    settings.BETTER_AUTH_SECRET,
                    algorithms=[settings.JWT_ALGORITHM],
                    options={
                        "verify_exp": True,  # Verify expiration
                        "verify_nbf": True,  # Verify not-before
                        "verify_iat": True,  # Verify issued-at
                        "verify_aud": False, # Audience verification handled separately if needed
                    }
                )

                # Additional security checks
                # Check that the token has required claims
                if "sub" not in payload:
                    raise JWTError("Missing required 'sub' claim in JWT token")

                # Check that the token issuer matches expected issuer if present
                if "iss" in payload and payload["iss"] != "better-auth":
                    logger.warning(f"Unexpected token issuer: {payload['iss']} for request: {request.method} {request.url.path}")
                    # Depending on requirements, we might want to reject this token
                    # For now, we'll just log it and continue

                # Attach user info to request state
                request.state.user = payload
                request.state.is_authenticated = True

            except JWTError as e:
                # Token is invalid or expired
                request.state.user = None
                request.state.is_authenticated = False
                logger.warning(f"Invalid JWT token for request: {request.method} {request.url.path} - Error: {str(e)}")
        else:
            # No authorization header provided
            request.state.user = None
            request.state.is_authenticated = False

        response = await call_next(request)
        return response