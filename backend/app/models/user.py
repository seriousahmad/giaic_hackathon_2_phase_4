from sqlmodel import SQLModel, Field, Relationship
from typing import Optional
from datetime import datetime
import uuid
from enum import Enum


class ProviderEnum(str, Enum):
    EMAIL = "email"
    GOOGLE = "google"
    GITHUB = "github"


class UserBase(SQLModel):
    email: str = Field(unique=True, nullable=False, max_length=255, index=True)
    name: Optional[str] = Field(default=None, max_length=255)
    provider: Optional[ProviderEnum] = Field(default=ProviderEnum.EMAIL)
    provider_id: Optional[str] = Field(default=None, max_length=255)


class User(UserBase, table=True):
    __tablename__ = "users"

    id: Optional[uuid.UUID] = Field(default_factory=uuid.uuid4, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Password field (nullable for OAuth users)
    hashed_password: Optional[str] = Field(default=None, max_length=255)

    # Relationships - using string references to avoid circular imports
    todos: list["Todo"] = Relationship(back_populates="user", sa_relationship_kwargs={"cascade": "all, delete-orphan"})
    sessions: list["AuthSession"] = Relationship(back_populates="user", sa_relationship_kwargs={"cascade": "all, delete-orphan"})


class UserCreate(UserBase):
    password: str


class UserUpdate(SQLModel):
    name: Optional[str] = None
    email: Optional[str] = None


class UserPublic(UserBase):
    id: uuid.UUID
    created_at: datetime
    updated_at: datetime