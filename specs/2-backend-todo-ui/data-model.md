# Data Model: Backend Implementation with Authentication and Database for Todo App

**Feature**: 2-backend-todo-ui
**Created**: 2026-01-20
**Status**: Final

## Entity Definitions

### User
**Description**: Represents a registered user of the application, containing unique identifier, authentication information, and profile details.

**Fields**:
- `id`: UUID (Primary Key) - Unique identifier for the user
- `email`: String (Unique, Indexed) - User's email address for login
- `name`: String (Optional) - User's display name
- `hashed_password`: String (Optional) - BCrypt hashed password for email/password authentication
- `provider`: String (Optional) - Authentication provider ('email', 'google', 'github')
- `provider_id`: String (Optional) - Provider-specific user ID for OAuth users
- `created_at`: DateTime - Timestamp of user creation
- `updated_at`: DateTime - Timestamp of last update

**Validation Rules**:
- Email must be a valid email format
- Email must be unique across all users
- Name length must be 1-255 characters if provided
- Provider must be one of ['email', 'google', 'github'] if specified

**Relationships**:
- One-to-Many: User -> Todo (via user_id foreign key)

### Todo
**Description**: Represents a task item owned by a specific user, containing task details, status, and timestamps.

**Fields**:
- `id`: UUID (Primary Key) - Unique identifier for the todo
- `title`: String - Title of the todo item (required)
- `description`: Text (Optional) - Detailed description of the todo
- `completed`: Boolean - Completion status (default: False)
- `user_id`: UUID (Foreign Key) - Reference to the owning user
- `created_at`: DateTime - Timestamp of todo creation
- `updated_at`: DateTime - Timestamp of last update

**Validation Rules**:
- Title length must be 1-255 characters
- User_id must reference an existing user
- Completed field defaults to False

**Relationships**:
- Many-to-One: Todo -> User (via user_id foreign key)

### Authentication Session (Conceptual)
**Description**: Represents a user's authenticated state, though tokens are managed by Better Auth. We'll track sessions if needed for additional security features.

**Fields** (if implemented):
- `id`: UUID (Primary Key) - Unique identifier for the session
- `user_id`: UUID (Foreign Key) - Reference to the user
- `token_hash`: String - Hash of the JWT token
- `expires_at`: DateTime - Expiration timestamp
- `created_at`: DateTime - Timestamp of session creation

## Database Schema (SQL)

```sql
-- Users table
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE NOT NULL,
    name VARCHAR(255),
    hashed_password VARCHAR(255),
    provider VARCHAR(50), -- 'email', 'google', 'github'
    provider_id VARCHAR(255), -- for OAuth providers
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Todos table
CREATE TABLE todos (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    title VARCHAR(255) NOT NULL,
    description TEXT,
    completed BOOLEAN DEFAULT FALSE,
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Indexes
CREATE INDEX idx_todos_user_id ON todos(user_id);
CREATE INDEX idx_todos_completed ON todos(completed);
CREATE INDEX idx_users_provider_id ON users(provider, provider_id);
CREATE INDEX idx_users_email ON users(email);
```

## State Transitions

### Todo State Transitions
- **Incomplete** -> **Complete**: When user marks todo as completed
- **Complete** -> **Incomplete**: When user unmarks todo as completed

### User Authentication States
- **Unregistered** -> **Registered**: When user completes registration process
- **Logged Out** -> **Logged In**: When user authenticates successfully
- **Logged In** -> **Logged Out**: When user logs out or token expires

## Constraints

### Referential Integrity
- Todos must have a valid user_id that references an existing user
- When a user is deleted, all their todos are automatically deleted (CASCADE)

### Data Validation
- Email uniqueness constraint prevents duplicate accounts
- Provider field restricted to specific values for OAuth integration
- Title required for todos to ensure meaningful entries

### Security Constraints
- All user-sensitive data encrypted at rest where applicable
- Foreign key constraints ensure data consistency
- Proper indexing for efficient query performance while maintaining security