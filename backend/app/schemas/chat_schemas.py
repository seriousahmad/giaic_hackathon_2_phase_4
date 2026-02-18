from pydantic import BaseModel
from typing import Optional, List, Dict, Any
import uuid


class ChatRequest(BaseModel):
    """Request schema for the chat endpoint"""
    message: str
    conversation_id: Optional[str] = None  # Optional UUID for continuing conversation


class ToolCallSchema(BaseModel):
    """Schema for tool call information"""
    name: str
    parameters: Dict[str, Any]
    result: Optional[Dict[str, Any]] = None


class ChatResponse(BaseModel):
    """Response schema for the chat endpoint"""
    response: str
    conversation_id: str
    tool_calls: List[ToolCallSchema] = []
    error: Optional[str] = None


class ConversationHistoryItem(BaseModel):
    """Schema for a single conversation history item"""
    role: str  # "user", "assistant", "system", "tool"
    content: str
    timestamp: Optional[str] = None


class GetConversationRequest(BaseModel):
    """Request schema to retrieve conversation history"""
    conversation_id: str


class GetConversationResponse(BaseModel):
    """Response schema for retrieving conversation history"""
    conversation_id: str
    history: List[ConversationHistoryItem]
    created_at: str
    updated_at: str