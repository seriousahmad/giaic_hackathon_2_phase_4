"""
Development server for the Todo backend application
Uses an in-memory SQLite database for testing purposes
"""
import os
import sys
from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.main import create_app
from app.config.settings import settings

# Override the database URL to use an in-memory SQLite database for testing
os.environ["DATABASE_URL"] = "sqlite+aiosqlite:///:memory:"

def run_development_server():
    """Run the development server with in-memory database"""
    print(f"Starting {settings.APP_NAME} in development mode...")
    print(f"Using in-memory database for testing")

    # Create the app with the overridden database URL
    app = create_app()

    import uvicorn
    uvicorn.run(
        app,
        host="127.0.0.1",
        port=8000,
        reload=True,
        log_level="info"
    )

if __name__ == "__main__":
    run_development_server()