from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config.settings import settings
from app.api.v1.api import api_router
from app.database.session import engine
from app.models.base import SQLModel
from app.utils.logging import setup_logging
from app.utils.exceptions import register_error_handlers
import asyncio


# Setup logging
setup_logging()

# Create the FastAPI application
app = FastAPI(
    title=settings.PROJECT_NAME,
    version="1.0.0",
    description="Backend API for Todo application with authentication and database integration",
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)


# Configure CORS middleware
if settings.BACKEND_CORS_ORIGINS:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[str(origin) for origin in settings.BACKEND_CORS_ORIGINS],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
else:
    # For development, allow all origins
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # Allow all origins in development
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )


# Register error handlers
register_error_handlers(app)


@app.on_event("startup")
async def startup():
    """Initialize the database"""
    from sqlalchemy.exc import InvalidRequestError
    try:
        async with engine.begin() as conn:
            # Create tables for all databases, including in-memory SQLite
            # This is needed for the auth functionality to work properly
            # For PostgreSQL/Neon, make sure to handle UUID columns properly
            await conn.run_sync(SQLModel.metadata.create_all)
    except Exception as e:
        # Log the error but don't crash the application
        import logging
        logger = logging.getLogger(__name__)
        logger.warning(f"Could not initialize database: {e}. This is expected for testing environments.")
        # Still continue the application startup


# Include API routes
app.include_router(api_router, prefix=settings.API_V1_STR)


@app.get("/")
async def root():
    """Root endpoint for health check"""
    return {"message": "Todo Backend API is running!"}


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "todo-backend"}