import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.database.session import engine
from sqlmodel import Session, delete
from app.models.user import User
from app.models.todo import Todo
import uuid


@pytest.fixture
def client():
    """Create a test client for the FastAPI app"""
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture(autouse=True)
def clean_database():
    """Clean the database before each test"""
    with Session(engine) as session:
        # Delete all todos and users
        statement = delete(Todo)
        session.exec(statement)
        statement = delete(User)
        session.exec(statement)
        session.commit()


def test_todo_crud_operations(client):
    """Test all CRUD operations for todos"""
    # Register and login to get a token
    register_response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "todo_test@example.com",
            "password": "SecurePass123!",
            "name": "Todo Test User"
        }
    )

    assert register_response.status_code == 200
    token = register_response.json()["data"]["token"]

    # Create a todo
    create_response = client.post(
        "/api/v1/todos/",
        json={
            "title": "Test Todo",
            "description": "Test Description"
        },
        headers={"Authorization": f"Bearer {token}"}
    )

    assert create_response.status_code == 200
    create_data = create_response.json()
    assert create_data["success"] is True
    assert create_data["data"]["todo"]["title"] == "Test Todo"
    assert create_data["data"]["todo"]["description"] == "Test Description"

    # Get the created todo
    todo_id = create_data["data"]["todo"]["id"]
    get_response = client.get(
        f"/api/v1/todos/{todo_id}",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert get_response.status_code == 200
    get_data = get_response.json()
    assert get_data["success"] is True
    assert get_data["data"]["todo"]["id"] == todo_id
    assert get_data["data"]["todo"]["title"] == "Test Todo"

    # Update the todo
    update_response = client.put(
        f"/api/v1/todos/{todo_id}",
        json={
            "title": "Updated Todo",
            "completed": True
        },
        headers={"Authorization": f"Bearer {token}"}
    )

    assert update_response.status_code == 200
    update_data = update_response.json()
    assert update_data["success"] is True
    assert update_data["data"]["todo"]["title"] == "Updated Todo"
    assert update_data["data"]["todo"]["completed"] is True

    # Get all todos
    get_all_response = client.get(
        "/api/v1/todos/",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert get_all_response.status_code == 200
    get_all_data = get_all_response.json()
    assert get_all_data["success"] is True
    assert len(get_all_data["data"]["todos"]) == 1
    assert get_all_data["data"]["todos"][0]["title"] == "Updated Todo"

    # Delete the todo
    delete_response = client.delete(
        f"/api/v1/todos/{todo_id}",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert delete_response.status_code == 200
    delete_data = delete_response.json()
    assert delete_data["success"] is True

    # Verify the todo is deleted
    get_deleted_response = client.get(
        f"/api/v1/todos/{todo_id}",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert get_deleted_response.status_code == 404


def test_todo_data_isolation(client):
    """Test that users can only access their own todos"""
    # Register and login first user
    user1_register = client.post(
        "/api/v1/auth/register",
        json={
            "email": "user1@example.com",
            "password": "SecurePass123!",
            "name": "User 1"
        }
    )

    assert user1_register.status_code == 200
    user1_token = user1_register.json()["data"]["token"]

    # Register and login second user
    user2_register = client.post(
        "/api/v1/auth/register",
        json={
            "email": "user2@example.com",
            "password": "SecurePass123!",
            "name": "User 2"
        }
    )

    assert user2_register.status_code == 200
    user2_token = user2_register.json()["data"]["token"]

    # User 1 creates a todo
    create_response = client.post(
        "/api/v1/todos/",
        json={
            "title": "User 1 Todo",
            "description": "Only User 1 should see this"
        },
        headers={"Authorization": f"Bearer {user1_token}"}
    )

    assert create_response.status_code == 200
    todo_data = create_response.json()
    todo_id = todo_data["data"]["todo"]["id"]

    # User 2 tries to access User 1's todo (should fail)
    unauthorized_response = client.get(
        f"/api/v1/todos/{todo_id}",
        headers={"Authorization": f"Bearer {user2_token}"}
    )

    # This should return 403 Forbidden or 404 Not Found depending on implementation
    # Our implementation raises AuthorizationException which should return 403
    assert unauthorized_response.status_code in [403, 404]

    # User 1 should still be able to access their own todo
    authorized_response = client.get(
        f"/api/v1/todos/{todo_id}",
        headers={"Authorization": f"Bearer {user1_token}"}
    )

    assert authorized_response.status_code == 200
    authorized_data = authorized_response.json()
    assert authorized_data["data"]["todo"]["id"] == todo_id
    assert authorized_data["data"]["todo"]["title"] == "User 1 Todo"


def test_todo_filtering(client):
    """Test filtering todos by completion status"""
    # Register and login to get a token
    register_response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "filter_test@example.com",
            "password": "SecurePass123!",
            "name": "Filter Test User"
        }
    )

    assert register_response.status_code == 200
    token = register_response.json()["data"]["token"]

    # Create completed todo
    client.post(
        "/api/v1/todos/",
        json={
            "title": "Completed Todo",
            "description": "This is completed",
        },
        headers={"Authorization": f"Bearer {token}"}
    )

    # Create another todo and update it to be completed
    create_response = client.post(
        "/api/v1/todos/",
        json={
            "title": "Another Todo",
            "description": "This will be completed"
        },
        headers={"Authorization": f"Bearer {token}"}
    )

    todo_id = create_response.json()["data"]["todo"]["id"]
    client.put(
        f"/api/v1/todos/{todo_id}",
        json={"completed": True},
        headers={"Authorization": f"Bearer {token}"}
    )

    # Get all todos (should return 2)
    all_response = client.get(
        "/api/v1/todos/",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert all_response.status_code == 200
    all_data = all_response.json()
    assert len(all_data["data"]["todos"]) == 2

    # Get only completed todos
    completed_response = client.get(
        "/api/v1/todos/?completed=true",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert completed_response.status_code == 200
    completed_data = completed_response.json()
    assert len(completed_data["data"]["todos"]) == 1
    assert completed_data["data"]["todos"][0]["completed"] is True

    # Get only incomplete todos
    incomplete_response = client.get(
        "/api/v1/todos/?completed=false",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert incomplete_response.status_code == 200
    incomplete_data = incomplete_response.json()
    assert len(incomplete_data["data"]["todos"]) == 1
    assert incomplete_data["data"]["todos"][0]["completed"] is False