# Phase III Specification – AI Todo Chatbot (Cohere-powered, MCP-based)

## Specification Overview

This specification defines the implementation of an AI-powered chatbot for the Todo application, enabling natural language control of all Todo functionality. The chatbot integrates with the existing Phase II fullstack application using Cohere's API for AI reasoning and MCP tools for task operations, while maintaining the security and scalability of the existing architecture.

## Scope & Assumptions

### In Scope
- AI chatbot with natural language processing for Todo CRUD operations
- User identity queries (e.g., "Who am I?")
- MCP tool integration for task operations
- Cohere API integration for AI reasoning
- Conversation persistence in database
- Frontend chatbot UI integration
- JWT-based authentication with user isolation

### Out of Scope
- Changes to existing authentication system beyond integration
- Modification of existing Todo API endpoints
- Data migration from previous versions
- Third-party integrations beyond Cohere API

### Assumptions
- Cohere API key is properly configured in environment
- Existing Phase II backend infrastructure remains unchanged
- BetterAuth JWT authentication continues to function as designed
- Neon PostgreSQL database supports required schema extensions

## System Architecture (Phase III)

The system extends the existing Phase II architecture with AI chatbot capabilities:

1. **Frontend Layer**: Enhanced UI with chatbot panel and streaming responses
2. **Backend Layer**: Single stateless chat endpoint with MCP tool exposure
3. **AI Layer**: Cohere API integration for natural language processing
4. **Database Layer**: Extended schema with conversation and message models
5. **Authentication Layer**: JWT-based user isolation maintained

## Chat API Specification

### Endpoint: POST /api/{user_id}/chat
**Description**: Main chat endpoint for AI-powered Todo operations
**Authentication**: JWT token required, user_id extracted from token
**Request Body**:
```json
{
  "message": "Natural language query (e.g., 'Add a task to buy groceries')",
  "conversation_id": "Optional UUID for continuing conversation"
}
```

**Response**:
```json
{
  "response": "AI response text",
  "conversation_id": "UUID of conversation",
  "tool_calls": "Array of tool call results if applicable",
  "error": "Error message if applicable"
}
```

**Headers**:
- Authorization: Bearer {jwt_token}
- Content-Type: application/json

## Conversation Lifecycle & State Management

### State Management
- No in-memory state maintained on server
- All conversation history stored in database
- Conversation state reconstructed from database records
- Each conversation uniquely identified by UUID

### Lifecycle Flow
1. User sends message to chat endpoint
2. System retrieves/creates conversation record
3. AI processes message and determines required tools
4. Tools are executed with user isolation
5. Results are returned to AI for response generation
6. Messages are persisted to database
7. Response is sent back to user

## MCP Tool Contracts

### 1. add_task
**Purpose**: Create a new task for the authenticated user
**Parameters**:
- user_id (string): User identifier from JWT
- title (string): Task title
- description (string, optional): Task description

**Returns**:
```json
{
  "success": true,
  "task_id": 123,
  "message": "Task 'buy groceries' created successfully"
}
```

**Error Cases**:
- Invalid user_id
- Missing required parameters
- Database connection failure

### 2. list_tasks
**Purpose**: Retrieve tasks for the authenticated user
**Parameters**:
- user_id (string): User identifier from JWT
- status (string, optional): Filter by status ("all", "pending", "completed")

**Returns**:
```json
{
  "success": true,
  "tasks": [
    {
      "id": 123,
      "title": "Buy groceries",
      "completed": false,
      "created_at": "2026-02-03T10:00:00Z"
    }
  ],
  "count": 1
}
```

**Error Cases**:
- Invalid user_id
- Database connection failure

### 3. update_task
**Purpose**: Modify existing task properties
**Parameters**:
- user_id (string): User identifier from JWT
- task_id (integer): Task identifier to update
- title (string, optional): New task title
- completed (boolean, optional): New completion status

**Returns**:
```json
{
  "success": true,
  "task": {
    "id": 123,
    "title": "Updated task title",
    "completed": true
  },
  "message": "Task updated successfully"
}
```

**Error Cases**:
- Invalid user_id
- Task doesn't belong to user
- Task doesn't exist
- Database connection failure

### 4. delete_task
**Purpose**: Remove a task from user's list
**Parameters**:
- user_id (string): User identifier from JWT
- task_id (integer): Task identifier to delete

**Returns**:
```json
{
  "success": true,
  "message": "Task deleted successfully"
}
```

**Error Cases**:
- Invalid user_id
- Task doesn't belong to user
- Task doesn't exist
- Database connection failure

### 5. get_user_email
**Purpose**: Retrieve authenticated user's email address
**Parameters**:
- user_id (string): User identifier from JWT

**Returns**:
```json
{
  "success": true,
  "email": "user@example.com"
}
```

**Error Cases**:
- Invalid user_id
- User doesn't exist

## Cohere AI Integration & Reasoning Flow

### Architecture Pattern
Replace OpenAI/Gemini agent frameworks with manual orchestration loop:
1. Cohere chat API call → 2. Parse tool intent → 3. Execute MCP tool → 4. Append tool result → 5. Next Cohere call

### Prompt Engineering
The system will prompt Cohere to:
1. Analyze the user's natural language request
2. Determine the appropriate tool(s) to call
3. Extract necessary parameters from the request
4. Format the response as JSON with tool call instructions
5. Generate a natural language response to the user

### JSON Parsing
Structured JSON responses will be parsed to extract:
- Tool names for execution
- Parameters for tool calls
- Confidence levels for decision making
- Follow-up questions if clarification needed

### Error Handling
- Graceful fallback when JSON parsing fails
- Retry logic for API timeouts
- Human-readable error messages for users
- Logging of AI decisions for debugging

## Authentication & Authorization

### JWT Integration
- All chat endpoints require valid JWT tokens
- User ID extracted from JWT payload
- All operations validated against user ownership
- Session management handled by BetterAuth

### User Isolation
- Task operations filtered by user_id
- Conversation history isolated by user_id
- MCP tool calls include user_id for validation
- Database queries include user_id filters

### Security Measures
- No sensitive data exposed in AI responses
- Token validation occurs before processing
- Rate limiting applied to prevent abuse
- Audit logging for security monitoring

## Frontend Chatbot UI Specification

### UI Components
- **Chat Panel**: Dedicated section for chatbot interactions
- **Message History**: Display of conversation with AI responses
- **Input Field**: Text input for natural language queries
- **Send Button**: Submit message to AI backend
- **Loading Indicator**: Show processing state during AI operations

### User Experience
- **Streaming Responses**: Stepwise display of AI responses
- **System Confirmations**: Confirmation for destructive actions (deletes)
- **Error States**: Clear error messages when operations fail
- **Loading States**: Visual feedback during AI processing
- **Responsive Design**: Works on mobile and desktop devices

### Chatbot Icon
- **Design**: Minimalist icon matching existing UI design language
- **Color Scheme**: Works in both light and dark modes
- **Accessibility**: Proper contrast ratios and screen reader support
- **Positioning**: Integrated naturally into existing UI layout

## Error Handling & Edge Cases

### AI Service Failures
- Graceful degradation when Cohere API unavailable
- Fallback responses when AI processing fails
- User notification of service unavailability
- Retry mechanisms for transient failures

### Invalid User Queries
- Ambiguous requests: Ask for clarification
- Unsupported operations: Inform user of limitations
- Malformed input: Provide helpful error messages
- Security violations: Log and reject appropriately

### Database Issues
- Connection failures: Queue operations for retry
- Constraint violations: Handle gracefully with user feedback
- Data inconsistency: Validate inputs before processing
- Transaction failures: Rollback safely with error reporting

### User-Specific Issues
- Unauthorized access attempts: Reject with authentication error
- Cross-user data access: Block with security violation response
- Rate limiting: Throttle requests with appropriate messaging
- Session expiration: Redirect to authentication flow

## Acceptance Criteria & Test Scenarios

### Functional Tests
1. **Task Creation**: "Add a task to buy groceries" → Creates task successfully
2. **Task Listing**: "Show my tasks" → Returns user's task list
3. **Task Update**: "Mark task 1 as complete" → Updates completion status
4. **Task Deletion**: "Delete my third task" → Removes specified task
5. **User Identity**: "Who am I?" → Returns user's email address
6. **Compound Queries**: "Add weekly meeting and list pending tasks" → Executes both operations
7. **Confirmation Flow**: "Delete all tasks" → Asks for confirmation before deletion

### Performance Tests
- AI response time under 3 seconds
- API operations under 500ms
- Concurrent user support (100+ simultaneous conversations)
- Database query optimization for conversation retrieval

### Security Tests
- User isolation verification (users can't access others' data)
- JWT validation and token expiration handling
- Rate limiting effectiveness
- Input sanitization for security vulnerabilities

### Usability Tests
- Natural language understanding accuracy
- Error message clarity
- Conversation continuity across sessions
- Mobile responsiveness and accessibility

## Out of Scope

### Explicitly Excluded
- Integration with external calendar systems
- Email notifications for task updates
- Advanced analytics or reporting features
- Third-party service integrations beyond Cohere
- Offline capability for chatbot operations

### Future Enhancements
- Voice input/output capabilities
- Multi-language support
- Advanced task scheduling features
- Team/collaborative task management
- Machine learning model fine-tuning

## Success Definition

The AI Todo Chatbot implementation will be considered successful when:

1. **Functionality**: All natural language Todo operations work reliably (create, read, update, delete, toggle completion)
2. **User Experience**: Users can accomplish tasks through natural language with minimal confusion
3. **Performance**: AI responses delivered within 3 seconds, API operations under 500ms
4. **Security**: Complete user isolation maintained with no cross-user data access
5. **Reliability**: 99% uptime with graceful error handling
6. **Integration**: Seamless integration with existing frontend and backend systems
7. **Scalability**: Support for 100+ concurrent users without performance degradation

The implementation will be judged as production-ready when it meets all acceptance criteria, demonstrates robust error handling, and provides a natural, intuitive experience for users managing their tasks through conversational AI.