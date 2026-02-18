from sqlmodel import SQLModel, Field, Relationship
from typing import Optional
from datetime import datetime
import uuid


class AuthSessionBase(SQLModel):
    user_id: uuid.UUID = Field(foreign_key="users.id", nullable=False)
    token_hash: str = Field(max_length=255)
    expires_at: datetime = Field(default_factory=datetime.utcnow)


class AuthSession(AuthSessionBase, table=True):
    __tablename__ = "auth_sessions"

    id: Optional[uuid.UUID] = Field(default_factory=uuid.uuid4, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    user: "User" = Relationship(back_populates="sessions")


class AuthSessionCreate(AuthSessionBase):
    pass


class AuthSessionPublic(AuthSessionBase):
    id: uuid.UUID
    created_at: datetime