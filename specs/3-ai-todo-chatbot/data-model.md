# Data Model: AI Todo Chatbot

## Entity: Conversation
**Fields**:
- id (UUID, primary key): Unique identifier for the conversation
- user_id (string): Foreign key linking to user account
- created_at (datetime): Timestamp when conversation started
- updated_at (datetime): Timestamp of last activity

**Relationships**:
- One-to-many with Message entity
- Belongs to User entity

**Validation Rules**:
- user_id must exist in users table
- created_at and updated_at automatically managed

## Entity: Message
**Fields**:
- id (UUID, primary key): Unique identifier for the message
- conversation_id (UUID): Foreign key linking to conversation
- role (string): One of "user", "assistant", "system", "tool"
- content (text): The message content
- created_at (datetime): Timestamp when message was created
- tool_calls (JSON): Optional JSON containing tool call information

**Relationships**:
- Belongs to Conversation entity
- Many-to-one relationship

**Validation Rules**:
- conversation_id must exist in conversations table
- role must be one of allowed values
- content length reasonable limits
- tool_calls must be valid JSON when present

## Entity: Todo (Existing - Extended)
**Fields** (existing plus):
- id (int, primary key): Unique identifier
- user_id (string): Owner of the task
- title (string): Task title
- description (string, optional): Task description
- completed (boolean): Completion status
- created_at (datetime): Creation timestamp
- updated_at (datetime): Last update timestamp

**State Transitions**:
- pending → completed (when marked complete)
- completed → pending (when unmarked)

## Relationships
- User → Conversation (one-to-many)
- Conversation → Message (one-to-many)
- User → Todo (one-to-many)

## Indexes
- conversations.user_id: For efficient user isolation queries
- messages.conversation_id: For efficient conversation history retrieval
- messages.created_at: For chronological ordering