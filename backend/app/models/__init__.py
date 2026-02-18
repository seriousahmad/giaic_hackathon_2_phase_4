from .user import User, UserBase, UserCreate, UserUpdate, UserPublic
from .todo import Todo, TodoBase, TodoCreate, TodoUpdate, TodoPublic
from .session import AuthSession, AuthSessionBase, AuthSessionCreate, AuthSessionPublic

# Import base to make sure SQLModel metadata is captured
from .base import Base, BaseUUIDTimestamp

__all__ = [
    "User", "UserBase", "UserCreate", "UserUpdate", "UserPublic",
    "Todo", "TodoBase", "TodoCreate", "TodoUpdate", "TodoPublic",
    "AuthSession", "AuthSessionBase", "AuthSessionCreate", "AuthSessionPublic",
    "Base", "BaseUUIDTimestamp"
]

# Import all models to register them with SQLModel metadata
# This ensures that all table definitions are available to Alembic