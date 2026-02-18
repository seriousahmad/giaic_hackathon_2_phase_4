from sqlmodel import SQLModel
from typing import Optional
from datetime import datetime
import uuid


class TimestampMixin:
    """Mixin to add created_at and updated_at timestamp fields"""
    created_at: datetime = datetime.utcnow()
    updated_at: datetime = datetime.utcnow()


class UUIDMixin:
    """Mixin to add UUID primary key"""
    id: Optional[uuid.UUID] = None


# Base class combining both mixins
class BaseUUIDTimestamp(SQLModel, TimestampMixin, UUIDMixin, table=False):
    """Base class with UUID primary key and timestamps"""
    pass