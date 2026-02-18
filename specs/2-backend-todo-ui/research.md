# Research Document: Backend Implementation with Authentication and Database for Todo App

**Feature**: 2-backend-todo-ui
**Created**: 2026-01-20
**Status**: Completed

## R1: OAuth Provider Configuration

**Decision**: Use Better Auth's built-in OAuth provider integration for Google and GitHub
**Rationale**: Better Auth provides standardized OAuth integration that works seamlessly with JWT authentication. This approach reduces custom code and leverages well-tested authentication flows.
**Implementation Details**:
- Configure Google OAuth with `GOOGLE_CLIENT_ID` and `GOOGLE_CLIENT_SECRET`
- Configure GitHub OAuth with `GITHUB_CLIENT_ID` and `GITHUB_CLIENT_SECRET`
- Set up proper callback URLs for authentication flow
- Store provider information in user records for future reference

**Alternatives considered**:
- Direct OAuth implementation vs using Better Auth's built-in providers: Chose Better Auth approach for consistency with frontend authentication system
- Different OAuth scopes and permissions: Will use standard scopes for email and profile access

## R2: JWT Token Policies

**Decision**: Implement short-lived access tokens (15 minutes) with refresh tokens (7 days)
**Rationale**: This follows security best practices by minimizing the window of vulnerability for access tokens while providing reasonable user session duration. Refresh tokens allow for silent re-authentication without requiring users to log in again frequently.
**Implementation Details**:
- Access tokens expire after 15 minutes
- Refresh tokens expire after 7 days
- Refresh token rotation to prevent reuse of stolen tokens
- Automatic token refresh in API requests when needed

**Alternatives considered**:
- Short-lived access tokens with refresh tokens: Selected approach balances security and usability
- Longer-lived tokens with server-side invalidation: Less secure as longer-lived tokens pose greater risk if compromised

## R3: Database Connection Management

**Decision**: Configure async connection pooling with SQLAlchemy for Neon PostgreSQL
**Rationale**: Async operations are essential for a FastAPI application to maintain performance under load. Neon PostgreSQL works well with async SQLAlchemy connections.
**Implementation Details**:
- Use SQLAlchemy's async engine with connection pooling
- Pool size: 5-10 connections for typical usage
- Connection timeout: 30 seconds
- Async session management for all database operations

**Alternatives considered**:
- Default SQLModel/SQLAlchemy settings vs optimized pool sizes: Chose optimized settings for production use
- Sync vs async database operations: Selected async approach to match FastAPI's async nature

## Additional Research Findings

### Authentication Flow Integration
Better Auth on the frontend will generate JWT tokens that the backend can validate. The shared `BETTER_AUTH_SECRET` ensures both frontend and backend use the same signing key for token validation.

### Database Schema Optimization
Neon PostgreSQL's support for UUIDs makes them ideal for primary keys, providing globally unique identifiers without coordination. The foreign key relationship between todos and users ensures referential integrity while enabling efficient user-specific queries.

### Security Best Practices
- Passwords will be hashed using bcrypt with salt rounds of 12
- Rate limiting on authentication endpoints to prevent brute force attacks
- Input validation on all API endpoints to prevent injection attacks
- CORS configuration limited to allowed frontend origins only