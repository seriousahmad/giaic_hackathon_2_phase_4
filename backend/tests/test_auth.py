import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.database.session import engine
from sqlmodel import Session, delete
from app.models.user import User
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
        # Delete all users
        statement = delete(User)
        session.exec(statement)
        session.commit()


def test_register_new_user(client):
    """Test registering a new user"""
    response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "test@example.com",
            "password": "SecurePass123!",
            "name": "Test User"
        }
    )

    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert "token" in data["data"]
    assert data["data"]["user"]["email"] == "test@example.com"
    assert data["data"]["user"]["name"] == "Test User"


def test_login_with_registered_user(client):
    """Test logging in with a registered user"""
    # First register a user
    register_response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "login_test@example.com",
            "password": "SecurePass123!",
            "name": "Login Test User"
        }
    )

    assert register_response.status_code == 200

    # Now try to log in
    login_response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "login_test@example.com",
            "password": "SecurePass123!"
        }
    )

    assert login_response.status_code == 200
    data = login_response.json()
    assert data["success"] is True
    assert "token" in data["data"]


def test_invalid_login(client):
    """Test login with invalid credentials"""
    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "nonexistent@example.com",
            "password": "wrongpassword"
        }
    )

    assert response.status_code == 401


def test_get_current_user_profile(client):
    """Test getting current user profile with valid token"""
    # Register and login to get a token
    register_response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "profile_test@example.com",
            "password": "SecurePass123!",
            "name": "Profile Test User"
        }
    )

    assert register_response.status_code == 200
    token = register_response.json()["data"]["token"]

    # Get user profile with token
    response = client.get(
        "/api/v1/users/me",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["data"]["user"]["email"] == "profile_test@example.com"