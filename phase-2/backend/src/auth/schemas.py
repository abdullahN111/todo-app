from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime


class JWTPayload(BaseModel):
    """
    Schema representing the payload of a JWT token.

    This schema defines the structure of the JWT payload that is extracted
    from the token during verification.
    """
    sub: str = Field(..., description="Subject - typically the user ID")
    exp: int = Field(..., description="Expiration time as a Unix timestamp")
    iat: Optional[int] = Field(None, description="Issued at time as a Unix timestamp")
    nbf: Optional[int] = Field(None, description="Not before time as a Unix timestamp")
    iss: Optional[str] = Field(None, description="Issuer of the token")
    aud: Optional[str] = Field(None, description="Audience of the token")
    jti: Optional[str] = Field(None, description="JWT ID - unique identifier")

    # Additional user-specific claims can be included as extra fields
    email: Optional[str] = Field(None, description="User's email address")
    name: Optional[str] = Field(None, description="User's full name")
    role: Optional[str] = Field(None, description="User's role")
    permissions: Optional[List[str]] = Field(default_factory=list, description="List of user permissions")


class UserContext(BaseModel):
    """
    Schema representing the user context extracted from JWT.

    This schema defines the user information that is attached to the
    request state after successful JWT verification.
    """
    id: str = Field(..., description="Unique identifier for the user")
    email: Optional[str] = Field(None, description="User's email address")
    name: Optional[str] = Field(None, description="User's full name")
    role: Optional[str] = Field(None, description="User's role")
    permissions: List[str] = Field(default_factory=list, description="List of user permissions")
    authenticated_at: datetime = Field(default_factory=datetime.utcnow, description="Timestamp when authentication was validated")
    raw_payload: Dict[str, Any] = Field(default_factory=dict, description="Raw JWT payload for advanced use cases")


class AuthenticationState(BaseModel):
    """
    Schema representing the authentication state of a request.

    This schema defines the overall authentication status of a request,
    including whether the user is authenticated and any associated data.
    """
    is_authenticated: bool = Field(default=False, description="Whether the request has valid authentication")
    user: Optional[UserContext] = Field(None, description="User context if authenticated")
    token: Optional[str] = Field(None, description="Raw JWT token string")
    error: Optional[str] = Field(None, description="Error message if authentication failed")
    method: str = Field(default="bearer", description="Authentication method used")


class JWTVerificationResult(BaseModel):
    """
    Schema representing the result of JWT verification.

    This schema contains the outcome of the JWT verification process,
    including validity status and extracted claims.
    """
    is_valid: bool = Field(..., description="Whether the JWT is valid")
    payload: Optional[JWTPayload] = Field(None, description="Decoded JWT payload if valid")
    error_message: Optional[str] = Field(None, description="Error message if validation failed")
    user_context: Optional[UserContext] = Field(None, description="User context extracted from payload")