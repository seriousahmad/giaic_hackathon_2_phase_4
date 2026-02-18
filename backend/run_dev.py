"""
Development runner that uses SQLite for testing without needing PostgreSQL
"""
import os
import sys
from pathlib import Path

# Load environment variables from .env file if it exists
env_file = Path(__file__).parent / ".env"
if env_file.exists():
    from dotenv import load_dotenv
    load_dotenv(env_file)

# Use environment variable for DATABASE_URL, default to SQLite for development/testing
if "DATABASE_URL" not in os.environ:
    os.environ["DATABASE_URL"] = "sqlite+aiosqlite:///:memory:"

os.environ["ENVIRONMENT"] = "development"
if "SECRET_KEY" not in os.environ:
    os.environ["SECRET_KEY"] = "test-secret-key-for-development-only"

def run_dev_server():
    """Run the development server with configured database"""
    print("[DEV] Starting Todo Backend API in development mode...")

    # Determine which database is being used
    db_url = os.environ.get("DATABASE_URL", "sqlite+aiosqlite:///:memory:")
    if ":memory:" in db_url:
        print("[DEV] Using in-memory SQLite database for testing")
    else:
        # Hide sensitive parts of the URL for security
        safe_url = db_url.split("://")[0] + "://***:***@" + db_url.split("@")[-1] if "@" in db_url else db_url
        print(f"[DEV] Using database: {safe_url}")

    try:
        # Import after setting environment variables
        from app.main import app
        print("[DEV] Application loaded successfully")

        import uvicorn
        print("[DEV] Starting server on http://127.0.0.1:8000")
        print("[DEV] API docs available at http://127.0.0.1:8000/docs")

        uvicorn.run(
            "app.main:app",
            host="127.0.0.1",
            port=8000,
            reload=True,
            log_level="info"
        )
    except Exception as e:
        print(f"[ERROR] Error starting server: {e}")
        print("[INFO] Make sure you have installed dependencies with: poetry install")
        sys.exit(1)

if __name__ == "__main__":
    run_dev_server()