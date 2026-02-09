from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
import logging
from typing import Callable, Awaitable


# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


async def error_handler_middleware(
    request: Request,
    call_next: Callable[[Request], Awaitable]
):
    """
    Middleware to handle errors globally
    """
    try:
        response = await call_next(request)
        return response
    except HTTPException as exc:
        logger.error(f"HTTP error occurred: {exc.detail}")
        return JSONResponse(
            status_code=exc.status_code,
            content={"detail": exc.detail}
        )
    except Exception as exc:
        logger.error(f"Unhandled exception: {str(exc)}")
        return JSONResponse(
            status_code=500,
            content={"detail": "Internal server error"}
        )