#!/usr/bin/env python3
"""
Simple test script to check if the todo creation API is working correctly
"""

import requests
import json

# Base URL for the backend API
BASE_URL = "http://127.0.0.1:8000/api/v1"
HEALTH_URL = "http://127.0.0.1:8000/health"

def test_api_connection():
    """Test if the API is accessible"""
    try:
        response = requests.get(HEALTH_URL)
        print(f"Health check: {response.status_code} - {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"API connection failed: {e}")
        return False

def test_auth_flow():
    """Register and login to get a token"""
    # Register a test user
    register_data = {
        "email": "test@example.com",
        "password": "SecurePass123!",
        "name": "Test User"
    }

    try:
        response = requests.post(f"{BASE_URL}/auth/register", json=register_data)
        print(f"Registration: {response.status_code}")

        if response.status_code == 200:
            result = response.json()
            print(f"Registration response: {result}")

            if result.get("success") and result.get("data"):
                token = result["data"].get("token")
                user = result["data"].get("user")
                print(f"Got token: {token is not None}")
                return token
            else:
                print(f"Registration failed: {result}")
                return None
        else:
            print(f"Registration failed with status {response.status_code}: {response.text}")
            return None

    except Exception as e:
        print(f"Auth flow failed: {e}")
        return None

def test_create_todo(token):
    """Test creating a todo with the obtained token"""
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    todo_data = {
        "title": "Test Todo from API Test",
        "description": "This is a test todo created via API",
        "completed": False,  # This might cause an issue if not in the model
        "priority": "Medium",
        "tags": [],  # Sending array as the frontend does
        "due_date": None,
        "recurrence_pattern": None
    }

    try:
        print(f"Creating todo with data: {json.dumps(todo_data, indent=2)}")
        response = requests.post(f"{BASE_URL}/todos/", json=todo_data, headers=headers)
        print(f"Create todo response: {response.status_code}")
        print(f"Response body: {response.text}")

        if response.status_code == 200:
            result = response.json()
            print(f"Todo created successfully: {result}")
            return result
        else:
            print(f"Failed to create todo: {response.status_code}")
            return None

    except Exception as e:
        print(f"Create todo failed: {e}")
        return None

def main():
    print("Testing backend API...")

    # Test API connectivity
    if not test_api_connection():
        print("Cannot connect to API, exiting...")
        return

    # Test auth flow
    token = test_auth_flow()
    if not token:
        print("Cannot authenticate, exiting...")
        return

    # Test creating a todo
    test_create_todo(token)

if __name__ == "__main__":
    main()