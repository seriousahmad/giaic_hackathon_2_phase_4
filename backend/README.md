# Todo Backend API

Backend for the Todo application with authentication and database integration using FastAPI, SQLModel, and PostgreSQL.

## Features

- JWT-based authentication with refresh tokens
- OAuth integration (Google and GitHub)
- Secure todo CRUD operations with user data isolation
- Async database operations with PostgreSQL
- Comprehensive API documentation with Swagger/OpenAPI

## Prerequisites

- Python 3.12+
- Poetry (dependency manager)
- PostgreSQL database (for production) OR SQLite (for development/testing)
  - Production: Local PostgreSQL server, Neon PostgreSQL, or Docker container
  - Development: SQLite in-memory (included) or file-based database

## Installation

1. Clone the repository
2. Navigate to the backend directory: `cd backend`
3. Install dependencies: `poetry install`

## Database Setup

### Option 1: Production - PostgreSQL
1. Install PostgreSQL and start the server
2. Create a database: `CREATE DATABASE todo_db;`
3. Create a user: `CREATE USER todo_user WITH PASSWORD 'secure_password';`
4. Grant privileges: `GRANT ALL PRIVILEGES ON DATABASE todo_db TO todo_user;`

### Option 2: Production - Neon PostgreSQL
1. Sign up at https://neon.tech/
2. Create a new project
3. Get the connection string from the project dashboard

### Option 3: Development - SQLite (Default for testing)
No setup required - uses in-memory database automatically

### Option 4: Docker PostgreSQL
```bash
docker run --name todo-postgres -e POSTGRES_DB=todo_db -e POSTGRES_USER=user -e POSTGRES_PASSWORD=password -p 5432:5432 -d postgres:15
```

## Configuration

Create a `.env` file in the backend directory with the following variables:

```env
# Security
SECRET_KEY=your-super-secret-and-long-random-string-change-in-production
BETTER_AUTH_SECRET=your-better-auth-secret-change-in-production
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=15
REFRESH_TOKEN_EXPIRE_DAYS=7

# Database - Replace with your actual database connection string
# For PostgreSQL: postgresql+asyncpg://user:password@localhost:5432/todo_db
# For Neon: postgresql+asyncpg://username:password@ep-xxx.us-east-1.aws.neon.tech/dbname?sslmode=require
# For SQLite (development): sqlite+aiosqlite:///./todo.db or sqlite+aiosqlite:///:memory:
DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/todo_db

# OAuth (optional, for Google and GitHub login)
GOOGLE_CLIENT_ID=your-google-client-id
GOOGLE_CLIENT_SECRET=your-google-client-secret
GITHUB_CLIENT_ID=your-github-client-id
GITHUB_CLIENT_SECRET=your-github-client-secret

# Environment
ENVIRONMENT=development
```

## Running the Application

### For Development (with SQLite in-memory database)
```bash
# Install dependencies
poetry install

# Run with development server (uses SQLite)
python run_dev.py
```

### For Production (with PostgreSQL)
```bash
# Install dependencies
poetry install

# Set up environment variables with PostgreSQL connection
export DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/todo_db

# Run the application
poetry run uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

### Direct Uvicorn Command (for PostgreSQL)
```bash
poetry run uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

## Database Migrations

The application uses Alembic for database migrations:

1. To run the initial migration (after setting up the database):
```bash
# Install alembic if not already installed
poetry install

# Run the initial migration
alembic upgrade head
```

2. To create new migrations:
```bash
alembic revision --autogenerate -m "Description of changes"
alembic upgrade head
```

## API Documentation

Once the application is running, you can access:
- Interactive API documentation at http://localhost:8000/docs
- Alternative API documentation at http://localhost:8000/redoc
- Health check at http://localhost:8000/health

## Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register a new user
- `POST /api/v1/auth/login` - Login with email/password
- `POST /api/v1/auth/logout` - Logout (invalidate session)
- `GET /api/v1/auth/oauth/{provider}` - Initiate OAuth flow
- `GET /api/v1/auth/callback/{provider}` - OAuth callback

### Users
- `GET /api/v1/users/me` - Get current user profile
- `PUT /api/v1/users/me` - Update current user profile

### Todos
- `GET /api/v1/todos` - Get all user's todos (with pagination/filtering)
- `GET /api/v1/todos/{id}` - Get a specific todo
- `POST /api/v1/todos` - Create a new todo
- `PUT /api/v1/todos/{id}` - Update a todo
- `DELETE /api/v1/todos/{id}` - Delete a todo

## Testing

Run the tests using pytest:
```bash
poetry run pytest
```

Or with coverage:
```bash
poetry run pytest --cov=app --cov-report=html
```

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| SECRET_KEY | Secret key for JWT signing | your-secret-key-change-in-production |
| BETTER_AUTH_SECRET | Secret for Better Auth compatibility | your-better-auth-secret-change-in-production |
| DATABASE_URL | Database connection string | postgresql+asyncpg://user:password@localhost:5432/todo_db |
| JWT_ALGORITHM | Algorithm for JWT encoding | HS256 |
| ACCESS_TOKEN_EXPIRE_MINUTES | Access token expiration time | 15 |
| REFRESH_TOKEN_EXPIRE_DAYS | Refresh token expiration time | 7 |
| GOOGLE_CLIENT_ID | Google OAuth client ID | (empty) |
| GOOGLE_CLIENT_SECRET | Google OAuth client secret | (empty) |
| GITHUB_CLIENT_ID | GitHub OAuth client ID | (empty) |
| GITHUB_CLIENT_SECRET | GitHub OAuth client secret | (empty) |
| ENVIRONMENT | Environment mode (development/production) | development |

## Security Notes

- Change all default secrets before deploying to production
- Use HTTPS in production environments
- Implement rate limiting for authentication endpoints
- Regularly rotate secrets and tokens
- Monitor for suspicious authentication attempts

## Troubleshooting

### Common Issues

1. **Database connection errors**: Verify that PostgreSQL is running and the connection string is correct
2. **SSL Parameter errors**: Make sure your PostgreSQL URL includes proper SSL parameters for your provider
3. **JWT token issues**: Check that SECRET_KEY is properly set
4. **CORS errors**: Adjust BACKEND_CORS_ORIGINS in settings for production use
5. **OAuth configuration**: Ensure OAuth credentials are properly configured

### Development vs Production

- For development, use SQLite with the `run_dev.py` script
- For production, use PostgreSQL with proper connection parameters
- The application automatically adjusts database configuration based on the URL scheme