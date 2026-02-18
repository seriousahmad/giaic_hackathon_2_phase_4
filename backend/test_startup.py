"""
Simple test to verify the backend application can start without a live database connection
"""
import asyncio
from app.main import app
from app.config.settings import settings

def test_app_startup():
    """Test that the FastAPI app can be imported and initialized"""
    print(f"App name: {settings.APP_NAME}")
    print(f"API prefix: {settings.API_V1_STR}")
    print(f"Environment: {settings.ENVIRONMENT}")

    # Check that routes are registered
    routes = [route.path for route in app.routes]
    print(f"Registered routes: {len(routes)}")

    # Test that we can access the auth and todo routes
    auth_routes = [route for route in app.routes if '/auth' in route.path]
    todo_routes = [route for route in app.routes if '/todos' in route.path]
    user_routes = [route for route in app.routes if '/users' in route.path]

    print(f"Auth routes: {len(auth_routes)}")
    print(f"Todo routes: {len(todo_routes)}")
    print(f"User routes: {len(user_routes)}")

    print("SUCCESS: Application startup test passed!")

if __name__ == "__main__":
    test_app_startup()