from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime
import uuid
from sqlalchemy import Column, DateTime
from sqlalchemy.sql import func


class Base(SQLModel):
    """Base class for all models"""
    pass


class TimestampMixin:
    """Mixin to add created_at and updated_at timestamp fields"""
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)


class UUIDMixin:
    """Mixin to add UUID primary key"""
    id: Optional[uuid.UUID] = Field(default_factory=uuid.uuid4, primary_key=True)


# Base class combining both mixins
class BaseUUIDTimestamp(SQLModel, table=False):
    """Base class with UUID primary key and timestamps"""
    id: Optional[uuid.UUID] = Field(default_factory=uuid.uuid4, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)