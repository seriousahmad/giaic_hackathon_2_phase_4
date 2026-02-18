# Phase III Execution Plan – AI Todo Chatbot (Cohere + MCP)

## Plan Overview

### Purpose of Phase III
Phase III introduces a production-grade AI-powered chatbot that enables natural language control of all Todo functionality. The chatbot integrates with the existing Phase II fullstack application using Cohere's API for AI reasoning and MCP tools for task operations, while maintaining the security and scalability of the existing architecture.

### Relationship to Constitution & Specification
This plan implements the requirements defined in:
- Constitution v3.0 (February 03, 2026): Establishes AI-first development, stateless architecture, and security principles
- Specification: Details API contracts, MCP tool definitions, and frontend integration requirements

## Execution Strategy

### Agent-driven Workflow
- Claude Code agents execute implementation tasks without manual coding
- Sequential milestone progression with dependency validation
- Automated testing and validation at each phase
- Continuous integration with existing codebase

### Stateless Guarantees
- No server-side in-memory state maintained
- All conversation data persisted to database
- JWT-based authentication for session management
- Deterministic conversation reconstruction from DB records

### Tool-first AI Integration
- MCP tools exposed for AI reasoning and execution
- Cohere API used for natural language processing
- JSON-based tool call parsing and execution
- Manual orchestration loop replacing external agent frameworks

## Milestone Breakdown

### Phase III-A: Backend Foundations
**Objective**: Set up core backend infrastructure for chatbot functionality
**Files/Directories**:
- `backend/app/models/chat_models.py` - Conversation and Message models
- `backend/app/api/chat_routes.py` - Chat endpoint foundation
- `backend/app/tools/` - MCP tools directory
- `backend/app/core/config.py` - Cohere API configuration
- `backend/app/utils/` - Utility functions for AI integration

**Inputs**:
- Database_URL from environment
- COHERE_API_KEY from environment
- Existing todo models and authentication middleware

**Outputs**:
- Database models for conversation persistence
- Configuration for Cohere integration
- Base API router for chat functionality

**Validation Checks**:
- Models properly extend existing schema
- Environment variables properly configured
- Database connection established

### Phase III-B: MCP Tools
**Objective**: Implement five MCP tools for todo operations
**Files/Directories**:
- `backend/app/tools/todo_tools.py` - MCP tool implementations
- `backend/app/tools/base_tool.py` - Base tool class
- `backend/app/services/todo_service.py` - Business logic layer

**Inputs**:
- User authentication context
- Database connection
- Existing todo models

**Outputs**:
- add_task tool with proper parameters and return schema
- list_tasks tool with filtering capabilities
- update_task tool with validation
- delete_task tool with user isolation
- get_user_email tool with session access

**Validation Checks**:
- Tools properly validate user_id isolation
- All tools follow stateless architecture
- Error handling implemented for each tool

### Phase III-C: Cohere AI Integration
**Objective**: Implement Cohere-based AI reasoning and tool calling
**Files/Directories**:
- `backend/app/ai/cohere_client.py` - Cohere API wrapper
- `backend/app/ai/chat_orchestrator.py` - Orchestration logic
- `backend/app/ai/tool_parser.py` - JSON parsing for tool calls
- `backend/app/ai/prompts.py` - System prompts for AI

**Inputs**:
- COHERE_API_KEY from environment
- MCP tools from Phase III-B
- User messages and conversation context

**Outputs**:
- Cohere API integration with proper error handling
- Tool call parsing and execution logic
- Reasoning flow: input → analysis → tool selection → execution → response

**Validation Checks**:
- JSON parsing handles malformed responses gracefully
- Tool execution follows security protocols
- AI responses are properly formatted

### Phase III-D: Chat API Endpoint
**Objective**: Implement the main chat endpoint with full functionality
**Files/Directories**:
- `backend/app/api/chat_routes.py` - Complete chat endpoint implementation
- `backend/app/schemas/chat_schemas.py` - Request/response schemas
- `backend/app/middleware/chat_middleware.py` - Chat-specific middleware

**Inputs**:
- JWT authentication from BetterAuth
- User messages and conversation context
- MCP tools and AI orchestrator

**Outputs**:
- Complete POST `/api/{user_id}/chat` endpoint
- Proper request/response validation
- Conversation state management

**Validation Checks**:
- JWT authentication properly enforced
- User isolation maintained
- All functionality from specification implemented

### Phase III-E: Conversation Persistence
**Objective**: Implement database schema and operations for conversation storage
**Files/Directories**:
- `backend/app/models/chat_models.py` - Complete conversation models
- `backend/app/database/chat_repository.py` - Database operations
- `backend/app/database/migrations/` - Database migration files

**Inputs**:
- Existing database schema
- Conversation data from chat endpoint
- User authentication context

**Outputs**:
- Complete conversation and message models
- Database operations for CRUD on conversations
- Migration files for schema updates

**Validation Checks**:
- Database schema compatible with existing models
- Conversation state properly persisted and retrievable
- User isolation maintained in queries

### Phase III-F: Frontend Chatbot UI
**Objective**: Integrate chatbot UI into existing frontend application
**Files/Directories**:
- `frontend/components/chatbot/` - Chatbot UI components
- `frontend/components/chatbot/chat-panel.tsx` - Main chat panel
- `frontend/components/chatbot/chat-input.tsx` - Input component
- `frontend/components/chatbot/message-list.tsx` - Message display
- `frontend/components/chatbot/chat-icon.tsx` - Custom chatbot icon
- `frontend/lib/chat-api.ts` - Chat API client
- `frontend/app/dashboard/page.tsx` - Integration into dashboard

**Inputs**:
- Existing UI design system
- User authentication context
- Chat API endpoint

**Outputs**:
- Complete chatbot UI with messaging capabilities
- Custom chatbot icon compatible with light/dark mode
- API integration for sending/receiving messages
- Responsive design for all device sizes

**Validation Checks**:
- UI follows existing design language
- Chatbot feels native to existing application
- All functionality accessible and responsive

### Phase III-G: Final Validation & Demo Readiness
**Objective**: Complete integration testing and prepare for demonstration
**Files/Directories**:
- `backend/tests/integration/test_chat_api.py` - Integration tests
- `frontend/tests/e2e/chatbot.test.ts` - End-to-end tests
- `docs/demo-guide.md` - Demonstration instructions
- Update `README.md` with new functionality

**Inputs**:
- Complete implementation from all previous phases
- Test scenarios from specification
- User acceptance criteria

**Outputs**:
- Comprehensive test suite passing
- Demo-ready application with sample conversations
- Updated documentation
- Performance and security validation

**Validation Checks**:
- All acceptance criteria met
- Security vulnerabilities addressed
- Performance benchmarks achieved

## Step-by-Step Task Flow

### Phase III-A: Backend Foundations
1. Create database models for conversations and messages
2. Set up Cohere API configuration
3. Create base API router structure
4. Validate database connection and migrations

### Phase III-B: MCP Tools
1. Implement base tool class with common functionality
2. Create add_task tool with proper validation
3. Create list_tasks tool with filtering options
4. Create update_task tool with field validation
5. Create delete_task tool with user verification
6. Create get_user_email tool with session access
7. Test all tools with proper isolation

### Phase III-C: Cohere AI Integration
1. Create Cohere client with proper error handling
2. Implement prompt engineering for tool selection
3. Create JSON parser for tool call extraction
4. Build orchestration loop (reasoning → tool call → execution → response)
5. Add retry logic and fallback responses

### Phase III-D: Chat API Endpoint
1. Implement complete request/response validation
2. Integrate JWT authentication and user isolation
3. Connect AI orchestrator with MCP tools
4. Implement conversation state management
5. Add comprehensive error handling

### Phase III-E: Conversation Persistence
1. Complete conversation and message model definitions
2. Implement database repository operations
3. Create and apply database migrations
4. Test conversation state persistence and retrieval

### Phase III-F: Frontend Chatbot UI
1. Design and implement chat panel component
2. Create message display with proper formatting
3. Implement chat input with submission handling
4. Design and implement custom chatbot icon
5. Integrate with backend API
6. Test responsive design and accessibility

### Phase III-G: Final Validation & Demo Readiness
1. Execute comprehensive test suite
2. Perform security validation
3. Conduct performance testing
4. Prepare demo scenarios and documentation
5. Validate all acceptance criteria

## AI Orchestration Plan

### How Cohere Calls Are Structured
1. **Input Processing**: User message received and contextualized with conversation history
2. **Prompt Construction**: System instructions combined with user message and tool descriptions
3. **Cohere Request**: API call with structured prompt and tool definitions
4. **Response Analysis**: JSON parsing to extract tool calls and parameters
5. **Tool Execution**: MCP tools executed with proper user isolation
6. **Response Generation**: Final response crafted from tool results
7. **State Update**: Conversation persisted to database

### Reasoning → JSON Tool Call → Execution → Follow-up Response Loop
- **Step 1**: Analyze user intent and available tools
- **Step 2**: Generate JSON with tool name and parameters
- **Step 3**: Execute appropriate MCP tool with user_id validation
- **Step 4**: Format tool response for user consumption
- **Step 5**: Continue conversation or await next user input

### Failure and Retry Behavior
- **Cohere API Timeout**: Retry with exponential backoff
- **Invalid JSON Response**: Fallback to general response
- **Tool Execution Failure**: Return error message to user
- **Database Connection Issues**: Queue for retry, inform user of delay
- **Authentication Failure**: Immediate rejection with auth redirect

## Database Migration Plan

### New Tables
- **conversations**: Stores conversation metadata (id, user_id, created_at, updated_at)
- **messages**: Stores individual messages (id, conversation_id, role, content, created_at, tool_calls)

### Backward Compatibility
- Existing todo tables remain unchanged
- New tables linked via user_id foreign key
- Migration script handles schema updates safely

### Data Safety
- Transactions used for all migration operations
- Backup procedures documented before migration
- Rollback scripts provided for each migration

## Frontend Integration Plan

### UI Components
- **ChatPanel**: Main container for chat interface
- **MessageList**: Displays conversation history
- **ChatInput**: Handles user input and submission
- **LoadingIndicator**: Shows processing states
- **ConfirmationDialog**: Handles destructive action confirmations

### Chat Flow
1. User opens chat panel
2. Previous conversation history loads (if applicable)
3. User types message and submits
4. Loading state displayed during AI processing
5. AI response appears with tool execution results
6. Conversation state updated in UI and persisted

### Icon Integration
- **Design**: Minimalist icon matching existing UI language
- **Implementation**: SVG component with light/dark mode variants
- **Placement**: Integrated naturally in sidebar/navigation
- **Accessibility**: Proper labels and keyboard navigation

### UX Checkpoints
- All actions have clear visual feedback
- Error states are communicated effectively
- Loading states prevent user confusion
- Responsive design works on all screen sizes

## Security & Isolation Plan

### JWT Enforcement
- All chat endpoints require valid JWT tokens
- User ID extracted from token and validated
- Session expiration handled gracefully
- Token refresh implemented for long conversations

### user_id Scoping
- All database queries include user_id filters
- MCP tools validate user ownership before operations
- Conversation history isolated by user_id
- Cross-user data access prevented by design

### Tool Access Rules
- Tools only operate on user's own data
- Permission validation occurs before each operation
- Audit logging for all tool executions
- Rate limiting applied to prevent abuse

## Testing & Validation Strategy

### Manual Test Scenarios
- Task creation via natural language
- Task listing and filtering
- Task updates and completion toggling
- Task deletion with confirmation
- User identity queries ("Who am I?")
- Compound queries handling
- Error condition responses

### Judge Demo Flows
- "Add a task to buy groceries" → Verify task created
- "Show my tasks" → Verify tasks displayed
- "Mark task 1 as complete" → Verify status updated
- "Delete my third task" → Verify deletion with confirmation
- "Who am I?" → Verify user email returned
- "Add weekly meeting and list pending tasks" → Verify both operations

### Edge-case Validation
- Invalid user queries and clarifications
- API timeout and retry behavior
- Database connection failures
- Authentication token expiration
- Malformed JSON responses from AI

## Completion Criteria

### What "Done" Means for Phase III
- All five MCP tools fully functional with proper user isolation
- Cohere AI integration processing natural language queries
- Complete conversation persistence in database
- Frontend chatbot UI integrated seamlessly
- All security requirements satisfied
- Performance benchmarks met (AI response < 3s, API < 500ms)

### Required Demo Behaviors
- Natural language task creation and management
- User identity queries returning correct email
- Compound queries executing multiple operations
- Destructive actions requiring confirmation
- Error handling with graceful degradation
- Cross-user data isolation validated

### Repo Readiness Checklist
- [ ] All code committed and reviewed
- [ ] Tests passing (unit, integration, e2e)
- [ ] Security validation completed
- [ ] Performance benchmarks met
- [ ] Documentation updated
- [ ] Demo scenarios rehearsed
- [ ] Production deployment configuration ready