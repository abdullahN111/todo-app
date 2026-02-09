from fastapi import APIRouter
from datetime import datetime
from typing import Dict, Any
import asyncio

router = APIRouter()


@router.get("/health", response_model=Dict[str, Any])
async def health_check():
    """
    Health check endpoint to verify API and database readiness
    """
    # Simulate basic checks
    # In a real implementation, you would check actual database connectivity
    checks = {
        "database": "connected",  # This would be an actual check in production
        "api": "operational"
    }

    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "checks": checks
    }


@router.get("/", response_model=Dict[str, str])
async def root_status():
    """
    Root endpoint to verify API is running
    """
    return {"status": "running", "service": "Todo Backend API"}