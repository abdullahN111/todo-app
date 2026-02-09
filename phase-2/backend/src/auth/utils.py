"""
Utility functions for JWT operations.

This module provides helper functions for common JWT operations
including token validation, payload extraction, and utility functions
for working with JWT tokens in the authentication system.
"""

from datetime import datetime
from typing import Dict, Any, Optional
from jose import jwt, JWTError
from src.config.settings import settings


def decode_token_payload(token: str) -> Optional[Dict[str, Any]]:
    """
    Decode a JWT token and return its payload without verification.

    This function decodes the payload portion of a JWT token without
    verifying its signature or expiration. Use this only when you need
    to inspect token contents without full validation.

    Args:
        token: The JWT token string to decode

    Returns:
        Dict containing the token payload if valid format, None otherwise
    """
    try:
        # Decode the token without verification (unsafe in production for sensitive operations)
        # This is only for extracting payload information
        payload = jwt.get_unverified_claims(token)
        return payload
    except JWTError:
        return None
    except Exception:
        return None


def is_token_expired(token: str) -> bool:
    """
    Check if a JWT token is expired without verifying its signature.

    This function checks only the expiration time in the token without
    verifying its signature. Use this for quick expiration checks.

    Args:
        token: The JWT token string to check

    Returns:
        True if token is expired, False otherwise or if unable to decode
    """
    payload = decode_token_payload(token)
    if not payload:
        return True  # If we can't decode it, treat as expired

    exp = payload.get("exp")
    if not exp:
        return False  # No expiration claim, assume not expired

    try:
        exp_timestamp = int(exp)
        current_time = int(datetime.utcnow().timestamp())
        return current_time >= exp_timestamp
    except (ValueError, TypeError):
        return True


def extract_user_id_from_token(token: str) -> Optional[str]:
    """
    Extract the user ID (subject) from a JWT token.

    This function extracts the 'sub' claim from the token payload,
    which typically contains the user ID.

    Args:
        token: The JWT token string to extract user ID from

    Returns:
        User ID string if found and valid, None otherwise
    """
    payload = decode_token_payload(token)
    if not payload:
        return None

    return payload.get("sub")


def extract_user_email_from_token(token: str) -> Optional[str]:
    """
    Extract the user email from a JWT token.

    This function extracts the 'email' claim from the token payload,
    if it exists.

    Args:
        token: The JWT token string to extract email from

    Returns:
        User email string if found and valid, None otherwise
    """
    payload = decode_token_payload(token)
    if not payload:
        return None

    return payload.get("email")


def extract_user_name_from_token(token: str) -> Optional[str]:
    """
    Extract the user name from a JWT token.

    This function extracts the 'name' claim from the token payload,
    if it exists.

    Args:
        token: The JWT token string to extract name from

    Returns:
        User name string if found and valid, None otherwise
    """
    payload = decode_token_payload(token)
    if not payload:
        return None

    return payload.get("name")


def get_token_expiration_datetime(token: str) -> Optional[datetime]:
    """
    Get the expiration datetime from a JWT token.

    This function extracts the expiration timestamp from the token
    and returns it as a datetime object.

    Args:
        token: The JWT token string to extract expiration from

    Returns:
        Datetime object representing expiration time, or None if not found
    """
    payload = decode_token_payload(token)
    if not payload:
        return None

    exp = payload.get("exp")
    if not exp:
        return None

    try:
        exp_timestamp = int(exp)
        return datetime.fromtimestamp(exp_timestamp)
    except (ValueError, TypeError):
        return None


def validate_token_structure(token: str) -> bool:
    """
    Validate the basic structure of a JWT token.

    This function checks if the token has the correct JWT format
    (three parts separated by dots) without verifying the signature.

    Args:
        token: The JWT token string to validate

    Returns:
        True if token has valid JWT structure, False otherwise
    """
    if not token or not isinstance(token, str):
        return False

    parts = token.split('.')
    return len(parts) == 3


def get_token_issuer(token: str) -> Optional[str]:
    """
    Extract the issuer from a JWT token.

    This function extracts the 'iss' claim from the token payload,
    if it exists.

    Args:
        token: The JWT token string to extract issuer from

    Returns:
        Issuer string if found and valid, None otherwise
    """
    payload = decode_token_payload(token)
    if not payload:
        return None

    return payload.get("iss")


def is_token_valid_for_audience(token: str, expected_audience: str) -> bool:
    """
    Check if a JWT token is valid for a specific audience.

    This function checks if the 'aud' claim in the token matches
    the expected audience.

    Args:
        token: The JWT token string to check
        expected_audience: The expected audience value

    Returns:
        True if token is valid for the audience, False otherwise
    """
    payload = decode_token_payload(token)
    if not payload:
        return False

    aud = payload.get("aud")
    if isinstance(aud, str):
        return aud == expected_audience
    elif isinstance(aud, list):
        return expected_audience in aud
    else:
        return False


def extract_user_roles_from_token(token: str) -> list:
    """
    Extract user roles from a JWT token.

    This function extracts the 'role' or 'roles' claim from the token payload,
    if it exists.

    Args:
        token: The JWT token string to extract roles from

    Returns:
        List of roles if found, empty list otherwise
    """
    payload = decode_token_payload(token)
    if not payload:
        return []

    # Try different possible role claim names
    roles = payload.get("role", [])
    if isinstance(roles, str):
        roles = [roles]
    elif not isinstance(roles, list):
        roles = []

    # Also check for roles as a list
    roles.extend(payload.get("roles", []))

    return roles


def extract_user_permissions_from_token(token: str) -> list:
    """
    Extract user permissions from a JWT token.

    This function extracts the 'permissions' claim from the token payload,
    if it exists.

    Args:
        token: The JWT token string to extract permissions from

    Returns:
        List of permissions if found, empty list otherwise
    """
    payload = decode_token_payload(token)
    if not payload:
        return []

    permissions = payload.get("permissions", [])
    if isinstance(permissions, list):
        return permissions
    else:
        return []


def verify_token_signature(token: str) -> bool:
    """
    Verify the signature of a JWT token using the configured secret.

    This function verifies the token signature using the configured
    BETTER_AUTH_SECRET and JWT algorithm.

    Args:
        token: The JWT token string to verify

    Returns:
        True if signature is valid, False otherwise
    """
    try:
        jwt.decode(
            token,
            settings.BETTER_AUTH_SECRET,
            algorithms=[settings.JWT_ALGORITHM],
            options={"verify_signature": True, "verify_exp": False, "verify_nbf": False, "verify_iat": False}
        )
        return True
    except JWTError:
        return False


def get_token_iat_datetime(token: str) -> Optional[datetime]:
    """
    Get the issued-at datetime from a JWT token.

    This function extracts the issued-at timestamp from the token
    and returns it as a datetime object.

    Args:
        token: The JWT token string to extract issued-at from

    Returns:
        Datetime object representing issued-at time, or None if not found
    """
    payload = decode_token_payload(token)
    if not payload:
        return None

    iat = payload.get("iat")
    if not iat:
        return None

    try:
        iat_timestamp = int(iat)
        return datetime.fromtimestamp(iat_timestamp)
    except (ValueError, TypeError):
        return None


def create_access_token(data: dict) -> str:
    """
    Create a JWT access token with the provided data.

    Args:
        data: Dictionary containing the data to encode in the token

    Returns:
        Encoded JWT token string
    """
    import uuid
    from datetime import datetime, timedelta
    from src.config.settings import settings

    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=settings.JWT_EXPIRATION_DELTA // 60)  # Convert seconds to minutes

    to_encode.update({"exp": expire, "jti": str(uuid.uuid4())})

    encoded_jwt = jwt.encode(
        to_encode,
        settings.BETTER_AUTH_SECRET,
        algorithm=settings.JWT_ALGORITHM
    )

    return encoded_jwt


def hash_password(password: str) -> str:
    """
    Hash a password using bcrypt.

    Args:
        password: Plain text password to hash

    Returns:
        Hashed password string
    """
    import bcrypt

    # Bcrypt has a 72-byte password length limit, so we truncate if necessary
    # This is a security consideration - very long passwords should be handled carefully
    if len(password.encode('utf-8')) > 72:
        # Truncate to 72 bytes (not characters, to handle multi-byte UTF-8 characters properly)
        password_bytes = password.encode('utf-8')[:72]
        password = password_bytes.decode('utf-8', errors='ignore')

    # Encode password to bytes for bcrypt
    password_bytes = password.encode('utf-8')

    # Generate salt and hash the password
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password_bytes, salt)

    # Return the hashed password as a string
    return hashed.decode('utf-8')


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verify a plain password against a hashed password.

    Args:
        plain_password: Plain text password to verify
        hashed_password: Hashed password to compare against

    Returns:
        True if passwords match, False otherwise
    """
    import bcrypt

    # Encode the plain password to bytes for comparison
    plain_password_bytes = plain_password.encode('utf-8')
    hashed_password_bytes = hashed_password.encode('utf-8')

    # Verify the password using bcrypt
    return bcrypt.checkpw(plain_password_bytes, hashed_password_bytes)