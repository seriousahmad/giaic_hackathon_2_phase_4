#!/usr/bin/env python3
"""
Production startup script for the Todo Backend API
This script properly handles the database connection and startup process.
"""

import os
import sys
import subprocess
from typing import Optional


def check_database_connection(database_url: str) -> bool:
    """
    Check if we can connect to the database
    """
    if "sqlite" in database_url:
        # For SQLite, just check if we can create/access the database
        return True

    # For PostgreSQL, we'll rely on the application startup to validate
    # We can do a simple validation of the URL format
    if database_url.startswith("postgresql+asyncpg://"):
        return True

    return False


def validate_env_vars():
    """
    Validate required environment variables
    """
    required_vars = ["SECRET_KEY"]
    missing_vars = []

    for var in required_vars:
        if not os.getenv(var):
            missing_vars.append(var)

    if missing_vars:
        print(f"❌ Missing required environment variables: {', '.join(missing_vars)}")
        print("💡 Please set these variables or copy .env.example to .env and update the values")
        return False

    return True


def main():
    """
    Main startup function
    """
    print("🚀 Starting Todo Backend API...")

    # Check if .env file exists
    env_file = os.path.join(os.path.dirname(__file__), ".env")
    if not os.path.exists(env_file):
        print("⚠️  Warning: .env file not found")
        print("💡 Tip: Copy .env.example to .env and update with your configuration")
        print("   cp .env.example .env")

    # Validate environment variables
    if not validate_env_vars():
        sys.exit(1)

    # Check database URL
    database_url = os.getenv("DATABASE_URL", "postgresql+asyncpg://user:password@localhost:5432/todo_db")

    if not check_database_connection(database_url):
        print(f"❌ Invalid database URL format: {database_url}")
        print("💡 Make sure your DATABASE_URL starts with 'postgresql+asyncpg://'")
        sys.exit(1)

    # Check if database is available (for PostgreSQL)
    if "postgresql" in database_url and "localhost" in database_url:
        print("⚠️  Using localhost database - make sure PostgreSQL is running")

    print("✅ Environment validated successfully")

    # Run the application
    print("🏃 Running application on http://127.0.0.1:8000")
    print("📖 API documentation available at http://127.0.0.1:8000/docs")

    try:
        import uvicorn

        # Import the app (this will validate the configuration)
        print("🏗️  Loading application...")

        # Set environment for the import
        os.environ.setdefault("DATABASE_URL", database_url)

        from app.main import app

        print("✅ Application loaded successfully")
        print("✨ Todo Backend API is ready!")

        # Run with uvicorn
        uvicorn.run(
            "app.main:app",
            host="127.0.0.1",
            port=8000,
            reload=True,
            log_level="info"
        )

    except ImportError as e:
        print(f"❌ Failed to import application: {e}")
        print("💡 Make sure all dependencies are installed:")
        print("   cd backend && poetry install")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Failed to start application: {e}")
        if "sslmode" in str(e):
            print("💡 SSL configuration issue detected:")
            print("   - Check your DATABASE_URL for proper format")
            print("   - For Neon: postgresql+asyncpg://user:pass@ep-xxxx.region.aws.neon.tech/dbname?sslmode=require")
            print("   - For local: postgresql+asyncpg://user:pass@localhost:5432/dbname")
        sys.exit(1)


if __name__ == "__main__":
    main()