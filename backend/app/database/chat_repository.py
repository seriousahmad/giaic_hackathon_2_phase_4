from typing import Optional, List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from datetime import datetime
import uuid

from ..models.chat_models import Conversation, Message


class ChatRepository:
    """Repository class for chat-related database operations"""

    def __init__(self, db_session: AsyncSession):
        self.db_session = db_session

    async def create_conversation(self, user_id: str) -> Conversation:
        """Create a new conversation for a user"""
        conversation = Conversation(
            user_id=user_id
        )
        self.db_session.add(conversation)
        await self.db_session.commit()
        await self.db_session.refresh(conversation)
        return conversation

    async def get_conversation(self, conversation_id: uuid.UUID, user_id: str) -> Optional[Conversation]:
        """Get a specific conversation for a user (enforces user isolation)"""
        query = select(Conversation).where(
            Conversation.id == conversation_id,
            Conversation.user_id == user_id
        )
        result = await self.db_session.execute(query)
        return result.scalar_one_or_none()

    async def update_conversation(self, conversation: Conversation) -> Conversation:
        """Update a conversation"""
        conversation.updated_at = datetime.utcnow()
        self.db_session.add(conversation)
        await self.db_session.commit()
        await self.db_session.refresh(conversation)
        return conversation

    async def create_message(
        self,
        conversation_id: uuid.UUID,
        role: str,
        content: str,
        tool_calls: Optional[str] = None
    ) -> Message:
        """Create a new message in a conversation"""
        message = Message(
            conversation_id=conversation_id,
            role=role,
            content=content,
            tool_calls=tool_calls
        )
        self.db_session.add(message)
        await self.db_session.commit()
        await self.db_session.refresh(message)
        return message

    async def get_messages_by_conversation(
        self,
        conversation_id: uuid.UUID,
        limit: Optional[int] = None,
        offset: int = 0
    ) -> List[Message]:
        """Get messages for a conversation"""
        query = select(Message).where(
            Message.conversation_id == conversation_id
        ).order_by(Message.created_at.asc())

        if limit:
            query = query.limit(limit)
        if offset:
            query = query.offset(offset)

        result = await self.db_session.execute(query)
        return result.scalars().all()

    async def get_recent_messages(
        self,
        conversation_id: uuid.UUID,
        limit: int = 10
    ) -> List[Message]:
        """Get the most recent messages from a conversation"""
        query = select(Message).where(
            Message.conversation_id == conversation_id
        ).order_by(Message.created_at.desc()).limit(limit)

        result = await self.db_session.execute(query)
        messages = result.scalars().all()
        # Reverse to return in chronological order
        return list(reversed(messages))

    async def get_conversation_history(self, conversation_id: uuid.UUID) -> List[dict]:
        """Get full conversation history as a list of dictionaries"""
        messages = await self.get_messages_by_conversation(conversation_id)
        return [
            {
                "role": msg.role,
                "content": msg.content,
                "timestamp": msg.created_at.isoformat() if msg.created_at else None,
                "tool_calls": msg.tool_calls
            }
            for msg in messages
        ]

    async def delete_conversation(self, conversation_id: uuid.UUID, user_id: str) -> bool:
        """Delete a conversation for a user (enforces user isolation)"""
        conversation = await self.get_conversation(conversation_id, user_id)
        if not conversation:
            return False

        await self.db_session.delete(conversation)
        await self.db_session.commit()
        return True

    async def get_user_conversations(self, user_id: str, limit: int = 20, offset: int = 0) -> List[Conversation]:
        """Get all conversations for a user"""
        query = select(Conversation).where(
            Conversation.user_id == user_id
        ).order_by(Conversation.updated_at.desc()).limit(limit).offset(offset)

        result = await self.db_session.execute(query)
        return result.scalars().all()

    async def update_message(self, message: Message) -> Message:
        """Update a message"""
        self.db_session.add(message)
        await self.db_session.commit()
        await self.db_session.refresh(message)
        return message