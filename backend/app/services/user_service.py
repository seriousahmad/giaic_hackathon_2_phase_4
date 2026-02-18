from typing import Optional
from sqlmodel import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.user import User, UserCreate, UserUpdate
from app.auth.password import hash_password, verify_password
from app.utils.exceptions import DuplicateResourceException, ValidationException
import uuid


class UserService:
    @staticmethod
    async def create_user(*, session: AsyncSession, user_create: UserCreate) -> User:
        """
        Create a new user with hashed password
        """
        # Check if user with email already exists
        result = await session.execute(select(User).where(User.email == user_create.email))
        existing_user = result.first()
        if existing_user:
            raise DuplicateResourceException("User", "email", user_create.email)

        # Hash the password
        hashed_password = hash_password(user_create.password)

        # Create user object
        user = User(
            email=user_create.email,
            name=user_create.name,
            hashed_password=hashed_password,
            provider="email"
        )

        # Add to session and commit
        session.add(user)
        await session.commit()
        await session.refresh(user)

        return user

    @staticmethod
    async def authenticate_user(*, session: AsyncSession, email: str, password: str) -> Optional[User]:
        """
        Authenticate user with email and password
        """
        result = await session.execute(select(User).where(User.email == email))
        user = result.scalar_one_or_none()

        if not user or not user.hashed_password:
            return None

        if not verify_password(password, user.hashed_password):
            return None

        return user

    @staticmethod
    async def get_user_by_id(*, session: AsyncSession, user_id: uuid.UUID) -> Optional[User]:
        """
        Get user by ID
        """
        user = await session.get(User, user_id)
        return user

    @staticmethod
    async def get_user_by_email(*, session: AsyncSession, email: str) -> Optional[User]:
        """
        Get user by email
        """
        result = await session.execute(select(User).where(User.email == email))
        user = result.first()
        return user

    @staticmethod
    async def update_user(*, session: AsyncSession, user_id: uuid.UUID, user_update: UserUpdate) -> Optional[User]:
        """
        Update user information
        """
        user = await session.get(User, user_id)
        if not user:
            return None

        # Update fields
        update_data = user_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(user, field, value)

        session.add(user)
        await session.commit()
        await session.refresh(user)

        return user

    @staticmethod
    async def delete_user(*, session: AsyncSession, user_id: uuid.UUID) -> bool:
        """
        Delete user by ID
        """
        user = await session.get(User, user_id)
        if not user:
            return False

        session.delete(user)
        await session.commit()
        return True