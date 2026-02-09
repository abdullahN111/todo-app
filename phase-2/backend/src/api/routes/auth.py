from fastapi import APIRouter, Depends, HTTPException, status, Form
from sqlmodel.ext.asyncio.session import AsyncSession
from typing import Dict, Any
import uuid

from src.api.deps import get_db_session
from src.auth.dependencies import get_current_user
from src.models.user import User, UserCreate
from src.auth.utils import create_access_token, verify_password, hash_password

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=Dict[str, Any])
async def register_user(
    username: str = Form(...),
    email: str = Form(...),
    password: str = Form(...),
    session: AsyncSession = Depends(get_db_session)
):
    """
    Register a new user with username, email, and password
    """
    from sqlmodel import select

    # Check if user with email already exists
    existing_user = await session.execute(
        select(User).where(User.email == email)
    )
    existing = existing_user.scalar_one_or_none()

    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User with this email already exists"
        )

    # Hash the password
    hashed_password = hash_password(password)

    # Create new user
    user = User(
        username=username,
        email=email,
        hashed_password=hashed_password
    )

    session.add(user)
    await session.commit()
    await session.refresh(user)

    # Create access token
    access_token = create_access_token(data={"sub": str(user.id), "email": user.email})

    return {
        "user": {
            "id": user.id,
            "username": user.username,
            "email": user.email
        },
        "access_token": access_token,
        "token_type": "bearer"
    }


@router.post("/login", response_model=Dict[str, Any])
async def login_user(
    email: str = Form(...),
    password: str = Form(...),
    session: AsyncSession = Depends(get_db_session)
):
    """
    Authenticate user and return access token
    """
    from sqlmodel import select

    # Find user by email
    result = await session.execute(
        select(User).where(User.email == email)
    )
    user = result.scalar_one_or_none()

    if not user or not user.hashed_password or not verify_password(password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Create access token
    access_token = create_access_token(data={"sub": str(user.id), "email": user.email})

    return {
        "user": {
            "id": user.id,
            "username": user.username,
            "email": user.email
        },
        "access_token": access_token,
        "token_type": "bearer"
    }


@router.post("/logout")
async def logout_user():
    """
    Logout user (client-side token removal is sufficient for stateless JWT)
    """
    return {"message": "Successfully logged out"}


@router.get("/me", response_model=Dict[str, Any])
async def get_current_user_info(
    current_user: dict = Depends(get_current_user)
):
    """
    Get current authenticated user information
    """
    return current_user


@router.post("/refresh", response_model=Dict[str, str])
async def refresh_token(
    current_user: dict = Depends(get_current_user)
):
    """
    Refresh access token for authenticated user
    """
    new_token = create_access_token(data={"sub": current_user.get("sub"), "email": current_user.get("email")})

    return {
        "access_token": new_token,
        "token_type": "bearer"
    }