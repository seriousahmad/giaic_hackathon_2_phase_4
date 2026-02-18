# Quickstart Guide: Backend Implementation with Authentication and Database for Todo App

**Feature**: 2-backend-todo-ui
**Created**: 2026-01-20

## Overview

This guide provides a quick overview of the backend implementation for the Todo application, including authentication, database integration, and API endpoints.

## Prerequisites

- Python 3.12+
- Poetry (dependency management)
- Neon PostgreSQL database
- Better Auth configured for frontend (shared JWT secret)

## Setup Instructions

### 1. Environment Variables

Create a `.env` file with the following variables:

```env
DATABASE_URL=postgresql+asyncpg://username:password@localhost:5432/todo_app
BETTER_AUTH_SECRET=your-super-secret-jwt-key-here
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=15
REFRESH_TOKEN_EXPIRE_DAYS=7
GOOGLE_CLIENT_ID=your-google-client-id
GOOGLE_CLIENT_SECRET=your-google-client-secret
GITHUB_CLIENT_ID=your-github-client-id
GITHUB_CLIENT_SECRET=your-github-client-secret
```

### 2. Project Structure

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application entry point
│   ├── database/            # Database configuration and models
│   │   ├── __init__.py
│   │   ├── base.py          # Base database classes
│   │   ├── models/          # SQLModel definitions
│   │   │   ├── __init__.py
│   │   │   ├── user.py      # User model
│   │   │   └── todo.py      # Todo model
│   │   └── session.py       # Database session management
│   ├── auth/                # Authentication module
│   │   ├── __init__.py
│   │   ├── jwt.py           # JWT token utilities
│   │   ├── oauth.py         # OAuth provider integration
│   │   ├── password.py      # Password hashing utilities
│   │   └── middleware.py    # Authentication middleware
│   ├── api/                 # API routes
│   │   ├── __init__.py
│   │   ├── deps.py          # Dependency injection
│   │   ├── v1/              # API version 1
│   │   │   ├── __init__.py
│   │   │   ├── auth.py      # Authentication endpoints
│   │   │   ├── todos.py     # Todo endpoints
│   │   │   └── users.py     # User endpoints
│   ├── services/            # Business logic
│   │   ├── __init__.py
│   │   ├── user_service.py  # User-related operations
│   │   └── todo_service.py  # Todo-related operations
│   └── utils/               # Utility functions
│       ├── __init__.py
│       └── security.py      # Security utilities
├── tests/                   # Test files
│   ├── __init__.py
│   ├── conftest.py          # Test configuration
│   ├── test_auth.py         # Authentication tests
│   ├── test_todos.py        # Todo tests
│   └── test_users.py        # User tests
├── pyproject.toml           # Project dependencies
└── README.md
```

### 3. Installation

1. Navigate to the backend directory:
```bash
cd backend
```

2. Install dependencies with Poetry:
```bash
poetry install
```

3. Activate the virtual environment:
```bash
poetry shell
```

4. Run database migrations:
```bash
python -m alembic upgrade head
```

5. Start the development server:
```bash
uvicorn app.main:app --reload --port 8000
```

## API Usage

### Authentication Flow

1. Register a new user:
```bash
curl -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "password": "securePassword", "name": "John Doe"}'
```

2. Login to get JWT token:
```bash
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "password": "securePassword"}'
```

3. Use the token for protected endpoints:
```bash
curl -X GET http://localhost:8000/api/v1/todos \
  -H "Authorization: Bearer YOUR_JWT_TOKEN"
```

### Todo Operations

#### Create a Todo
```bash
curl -X POST http://localhost:8000/api/v1/todos \
  -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"title": "New Todo", "description": "A sample todo"}'
```

#### Get User's Todos
```bash
curl -X GET http://localhost:8000/api/v1/todos \
  -H "Authorization: Bearer YOUR_JWT_TOKEN"
```

#### Update a Todo
```bash
curl -X PUT http://localhost:8000/api/v1/todos/TODO_ID \
  -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"title": "Updated Todo", "completed": true}'
```

#### Delete a Todo
```bash
curl -X DELETE http://localhost:8000/api/v1/todos/TODO_ID \
  -H "Authorization: Bearer YOUR_JWT_TOKEN"
```

## Running Tests

Execute the test suite with pytest:

```bash
pytest tests/ -v
```

For coverage report:
```bash
pytest tests/ --cov=app --cov-report=html
```

## Key Features

### Security
- JWT-based authentication with 15-minute access tokens
- OAuth support for Google and GitHub
- User data isolation - users can only access their own todos
- Passwords hashed with bcrypt
- Input validation on all endpoints

### Performance
- Async database operations with connection pooling
- Efficient indexing on frequently queried fields
- Proper error handling and response formatting

### Scalability
- Modular architecture with clear separation of concerns
- Easy to extend with new features
- Properly designed database schema with relationships

## Integration with Frontend

The backend is designed to work seamlessly with the Next.js frontend using Better Auth. The shared `BETTER_AUTH_SECRET` ensures JWT tokens generated by the frontend are validatable by the backend, enabling proper authentication flow across the full-stack application.