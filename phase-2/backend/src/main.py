from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import asyncio

from src.config.database import init_db
from src.api.routes import health, tasks
from src.api.routes.public import router as public_router
from src.api.routes.tasks_v2 import router as tasks_v2_router
from src.api.routes.auth import router as auth_router
from src.api.middleware.error_handler import error_handler_middleware
from src.auth.middleware import JWTMiddleware


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Initialize the database on startup
    await init_db()
    yield
    # Cleanup on shutdown if needed


app = FastAPI(title="Todo Backend API", version="1.0.0", lifespan=lifespan)

# Add JWT authentication middleware
app.add_middleware(JWTMiddleware)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Add error handling middleware
app.middleware("http")(error_handler_middleware)

# Include routers
app.include_router(health.router, prefix="", tags=["health"])
app.include_router(public_router, prefix="", tags=["public"])
app.include_router(auth_router, prefix="", tags=["auth"])  # auth_router already has prefix="/auth" internally
app.include_router(tasks.router, prefix="/tasks", tags=["tasks"])
app.include_router(tasks_v2_router, prefix="", tags=["tasks-v2"])

@app.get("/")
def read_root():
    return {"message": "Welcome to the Todo Backend API with JWT Verification"}