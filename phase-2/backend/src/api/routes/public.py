from fastapi import APIRouter


router = APIRouter()


@router.get("/public/info", tags=["public"])
async def get_public_info():
    """
    A public endpoint that does not require authentication
    """
    return {
        "message": "This is a public endpoint",
        "available_to": "all users without authentication",
        "purpose": "Demonstrates public vs protected endpoints"
    }


@router.get("/health", tags=["public"])
async def health_check():
    """
    Health check endpoint that does not require authentication
    """
    return {
        "status": "healthy",
        "service": "JWT Verification API",
        "version": "1.0.0"
    }