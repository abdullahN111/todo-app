from pydantic_settings import BaseSettings
from typing import Optional
import os


class Settings(BaseSettings):
    DATABASE_URL: str
    ENVIRONMENT: str = "development"
    LOG_LEVEL: str = "info"

    # JWT Configuration for Better Auth integration
    BETTER_AUTH_SECRET: str = os.getenv("BETTER_AUTH_SECRET", "")
    JWT_ALGORITHM: str = os.getenv("JWT_ALGORITHM", "HS256")
    JWT_EXPIRATION_DELTA: int = int(os.getenv("JWT_EXPIRATION_DELTA", "86400"))  # 24 hours in seconds

    # Additional settings for auth-aware API client
    BETTER_AUTH_URL: str = os.getenv("BETTER_AUTH_URL", "http://localhost:8000")
    NEXT_PUBLIC_API_BASE_URL: str = os.getenv("NEXT_PUBLIC_API_BASE_URL", "http://localhost:8000")

    class Config:
        env_file = ".env"
        extra = "allow"  # Allow additional fields in .env that aren't defined in the model


settings = Settings()