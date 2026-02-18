from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional
import uuid
import json

from ..database.session import get_session
from ..schemas.chat_schemas import ChatRequest, ChatResponse, ToolCallSchema
from ..models.chat_models import Message, Conversation
from ..middleware.chat_middleware import get_current_user
from ..ai.chat_orchestrator import chat_orchestrator
from ..database.chat_repository import ChatRepository
from ..utils.logger import logger

router = APIRouter(prefix="", tags=["chat"])

@router.post("/{user_id}/chat", response_model=ChatResponse)
async def chat(
    user_id: str,
    chat_request: ChatRequest,
    db: AsyncSession = Depends(get_session),
    current_user: dict = Depends(get_current_user)
):
    """
    Main chat endpoint for AI-powered Todo operations
    """
    try:
        # Verify that the user_id matches the authenticated user
        if not user_id or str(current_user.get("user_id")) != str(user_id):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Unauthorized: User ID mismatch"
            )

        # Validate the request
        if not chat_request.message or len(chat_request.message.strip()) == 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Message cannot be empty"
            )

        # Use the chat repository to handle conversation persistence
        chat_repo = ChatRepository(db)

        # Get or create conversation
        conversation = None
        if chat_request.conversation_id:
            try:
                conversation_uuid = uuid.UUID(chat_request.conversation_id)
                conversation = await chat_repo.get_conversation(conversation_uuid, user_id)
            except ValueError:
                # If conversation_id is not a valid UUID, raise an error
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Invalid conversation ID format"
                )

            if not conversation:
                # If the conversation doesn't exist or doesn't belong to the user, deny access
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Conversation not found or access denied"
                )
        else:
            # Create a new conversation
            conversation = await chat_repo.create_conversation(user_id)

        # Save the user message to the conversation
        user_message = await chat_repo.create_message(
            conversation_id=conversation.id,
            role="user",
            content=chat_request.message
        )

        # Process the chat request using the orchestrator
        result = await chat_orchestrator.simple_process_request(
            user_id=user_id,
            message=chat_request.message,
            db_session=db
        )

        # Save the AI response to the conversation
        ai_message_content = result.get("response", "")

        # Store tool calls in the message if any
        tool_calls_str = None
        if result.get("tool_calls"):
            tool_calls_str = json.dumps(result["tool_calls"])

        ai_message = await chat_repo.create_message(
            conversation_id=conversation.id,
            role="assistant",
            content=ai_message_content,
            tool_calls=tool_calls_str
        )

        # Format tool calls for the response
        formatted_tool_calls = []
        if result.get("tool_calls"):
            for tc in result["tool_calls"]:
                formatted_tc = ToolCallSchema(
                    name=tc.get("name", ""),
                    parameters=tc.get("parameters", {}),
                    result=tc.get("result")
                )
                formatted_tool_calls.append(formatted_tc)

        # Prepare the response
        response = ChatResponse(
            response=result.get("response", "I processed your request."),
            conversation_id=str(conversation.id),
            tool_calls=formatted_tool_calls,
            error=result.get("error") if not result.get("success") else None
        )

        return response

    except HTTPException:
        # Re-raise HTTP exceptions as-is
        raise
    except Exception as e:
        # Log the error for debugging
        logger.error(f"Unexpected error in chat endpoint: {str(e)}", exc_info=True)

        # Return a safe error response
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred while processing your request"
        )