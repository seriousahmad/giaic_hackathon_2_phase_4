# Implementation Plan: Backend Implementation with Authentication and Database for Todo App

**Feature**: 2-backend-todo-ui
**Created**: 2026-01-20
**Status**: Draft
**Author**: Claude Code

## Technical Context

This plan outlines the implementation of a complete backend system for the todo application, including JWT-based authentication with Better Auth, database integration using SQLModel and Neon PostgreSQL, and OAuth support for Google and GitHub login. The system will provide secure, isolated access to todo data with proper user authentication and authorization.

**Key Technologies**:
- Python 3.12+
- FastAPI
- SQLModel
- Neon PostgreSQL
- PyJWT
- Better Auth (for frontend integration)

**Architecture**:
- RESTful API endpoints for all functionality
- JWT-based authentication and authorization
- SQLModel for database modeling and ORM
- User data isolation with user_id foreign key relationships
- OAuth integration for Google and GitHub providers

**Dependencies**:
- Neon PostgreSQL database service
- Better Auth configured with shared JWT secret
- Frontend Next.js application for authentication flow

**Unknowns**:
- Specific OAuth provider configurations and secrets
- Exact JWT token expiration policies
- Database connection pooling configuration

## Constitution Check

This implementation plan aligns with the Full-Stack Web Application Constitution:

✅ **Spec-First Development**: Building on the approved specification in specs/2-backend-todo-ui/spec.md
✅ **Security by Design**: Implementing JWT-based authentication and user data isolation from the ground up
✅ **Test-First Implementation**: Planning for pytest-based testing with 80%+ coverage
✅ **Full-Stack Integration**: Backend designed to work with existing Next.js frontend
✅ **Agentic Development Compliance**: Implementation will be performed through Claude Code agents
✅ **API-First Design**: All functionality exposed through RESTful API endpoints before frontend consumption

**Gates**:
- [x] All functional requirements from spec are addressed
- [x] Security requirements are met (authentication, data isolation)
- [x] API contracts are defined (see contracts/todo-api.yaml)
- [x] Database schema is designed (see data-model.md)
- [x] Testing strategy is planned

## Phase 0: Research & Resolution of Unknowns

### Research Tasks

#### R1: OAuth Provider Configuration
**Decision**: Use Better Auth's built-in OAuth provider integration for Google and GitHub
**Rationale**: Better Auth provides standardized OAuth integration that works seamlessly with JWT authentication. This approach reduces custom code and leverages well-tested authentication flows.
**Resolution**: See research.md for complete details on OAuth configuration approach.

#### R2: JWT Token Policies
**Decision**: Implement short-lived access tokens (15 minutes) with refresh tokens (7 days)
**Rationale**: This follows security best practices by minimizing the window of vulnerability for access tokens while providing reasonable user session duration.
**Resolution**: See research.md for complete details on JWT token policy decisions.

#### R3: Database Connection Management
**Decision**: Configure async connection pooling with SQLAlchemy for Neon PostgreSQL
**Rationale**: Async operations are essential for a FastAPI application to maintain performance under load. Neon PostgreSQL works well with async SQLAlchemy connections.
**Resolution**: See research.md for complete details on database connection management approach.

## Phase 1: Design & Architecture

### Data Model Design

#### User Entity
- id: UUID (primary key)
- email: String (unique, indexed)
- name: String (optional)
- created_at: DateTime
- updated_at: DateTime
- hashed_password: String (for email/password auth)
- provider: String (oauth provider if applicable)
- provider_id: String (oauth provider id if applicable)

#### Todo Entity
- id: UUID (primary key)
- title: String
- description: Text (optional)
- completed: Boolean (default: False)
- user_id: UUID (foreign key to User)
- created_at: DateTime
- updated_at: DateTime

#### Authentication Session Entity
- id: UUID (primary key)
- user_id: UUID (foreign key to User)
- token_hash: String (hashed JWT token)
- expires_at: DateTime
- created_at: DateTime

### API Contract Design

#### Authentication Endpoints
```
POST /auth/register
- Request: {email: string, password: string, name?: string}
- Response: {success: boolean, token?: string, user?: User}

POST /auth/login
- Request: {email: string, password: string}
- Response: {success: boolean, token: string, user: User}

POST /auth/oauth/callback
- Request: {provider: string, provider_token: string}
- Response: {success: boolean, token: string, user: User}

POST /auth/logout
- Headers: Authorization: Bearer {token}
- Response: {success: boolean}
```

#### Todo Endpoints
```
GET /todos
- Headers: Authorization: Bearer {token}
- Query: ?completed={true|false}&limit={number}&offset={number}
- Response: {todos: Todo[], total: number}

POST /todos
- Headers: Authorization: Bearer {token}
- Request: {title: string, description?: string}
- Response: {todo: Todo}

GET /todos/{id}
- Headers: Authorization: Bearer {token}
- Response: {todo: Todo}

PUT /todos/{id}
- Headers: Authorization: Bearer {token}
- Request: {title?: string, description?: string, completed?: boolean}
- Response: {todo: Todo}

DELETE /todos/{id}
- Headers: Authorization: Bearer {token}
- Response: {success: boolean}
```

#### User Profile Endpoints
```
GET /users/me
- Headers: Authorization: Bearer {token}
- Response: {user: User}

PUT /users/me
- Headers: Authorization: Bearer {token}
- Request: {name?: string, email?: string}
- Response: {user: User}
```

### Database Schema

Using SQLModel for database modeling with Neon PostgreSQL:

```sql
-- Users table
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE NOT NULL,
    name VARCHAR(255),
    hashed_password VARCHAR(255),
    provider VARCHAR(50), -- 'google', 'github', 'email'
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
```

## Phase 2: Implementation Strategy

### Component Breakdown

#### 1. Database Layer
- SQLModel models for User and Todo
- Async database session management
- Connection pooling configuration
- Database initialization and migrations

#### 2. Authentication Layer
- JWT token generation and validation
- User registration and login handlers
- OAuth provider integration
- Password hashing utilities
- Authentication middleware

#### 3. API Layer
- FastAPI application structure
- Authentication-protected endpoints
- Request/response validation with Pydantic
- Error handling and response formatting
- CORS and security headers

#### 4. Business Logic Layer
- User service (registration, login, profile management)
- Todo service (CRUD operations with user validation)
- Permission checking utilities
- Data validation and sanitization

#### 5. Testing Strategy
- Unit tests for individual components
- Integration tests for API endpoints
- Authentication flow tests
- Data isolation tests
- Aim for 80%+ code coverage

### Implementation Order

1. Set up project structure and dependencies
2. Implement database layer with SQLModel
3. Develop authentication system with JWT
4. Create API endpoints for todos
5. Integrate OAuth providers
6. Implement comprehensive testing
7. Performance optimization and documentation

## Phase 3: Deployment & Operations

### Environment Configuration
- Neon PostgreSQL connection details
- JWT secret configuration
- OAuth provider credentials
- CORS settings for frontend integration

### Monitoring & Observability
- API request logging
- Authentication attempt logging
- Error monitoring
- Performance metrics

### Security Considerations
- Input validation and sanitization
- Rate limiting for authentication endpoints
- Secure JWT handling
- Database query parameterization

## Success Criteria Verification

This plan ensures the implementation will meet all success criteria from the specification:

✅ **SC-001**: Users can register and authenticate successfully using both email/password and OAuth providers
✅ **SC-002**: Users can perform all Todo CRUD operations with response times under 500ms
✅ **SC-003**: The system achieves 80% code coverage with unit and integration tests
✅ **SC-004**: Data isolation is maintained with 100% accuracy - users can only access their own todos
✅ **SC-005**: API endpoints return appropriate HTTP status codes with meaningful error messages
✅ **SC-006**: Frontend dashboard can seamlessly integrate with backend API endpoints
✅ **SC-007**: Authentication tokens are validated correctly with 99.9% accuracy

## Risk Assessment

### High-Risk Areas
- OAuth provider integration complexity
- JWT token security implementation
- Database performance under load
- Data isolation correctness

### Mitigation Strategies
- Thorough testing of authentication flows
- Security-focused code review process
- Performance testing with realistic loads
- Comprehensive data isolation validation