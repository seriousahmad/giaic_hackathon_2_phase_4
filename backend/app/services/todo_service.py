from typing import Optional, List
from sqlmodel import select
from sqlalchemy import func
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.todo import Todo, TodoCreate, TodoUpdate
from app.models.user import User
from app.utils.exceptions import ResourceNotFoundException, AuthorizationException
import uuid


class TodoService:
    @staticmethod
    async def create_todo(*, session: AsyncSession, user_id: uuid.UUID, todo_create: TodoCreate) -> Todo:
        """
        Create a new todo for a user
        """
        # Create todo object
        todo = Todo(
            title=todo_create.title,
            description=todo_create.description,
            completed=todo_create.completed,
            priority=getattr(todo_create, 'priority', 'Medium'),  # Handle potential missing attribute
            tags=getattr(todo_create, 'tags', '[]'),  # Handle potential missing attribute
            due_date=getattr(todo_create, 'due_date', None),  # Handle potential missing attribute
            recurrence_pattern=getattr(todo_create, 'recurrence_pattern', None),  # Handle potential missing attribute
            user_id=user_id
        )

        # Add to session and commit
        session.add(todo)
        await session.commit()
        await session.refresh(todo)

        return todo

    @staticmethod
    async def get_todo_by_id(*, session: AsyncSession, todo_id: uuid.UUID, user_id: uuid.UUID) -> Optional[Todo]:
        """
        Get a specific todo by ID for a user
        """
        todo = await session.get(Todo, todo_id)

        if not todo:
            return None

        # Check if todo belongs to the user
        if todo.user_id != user_id:
            raise AuthorizationException(detail="You don't have permission to access this todo")

        return todo

    @staticmethod
    async def get_todos_by_user(*, session: AsyncSession, user_id: uuid.UUID,
                                completed: Optional[bool] = None,
                                limit: int = 10,
                                offset: int = 0) -> List[Todo]:
        """
        Get all todos for a user with optional filtering
        """
        query = select(Todo).where(Todo.user_id == user_id)

        if completed is not None:
            query = query.where(Todo.completed == completed)

        query = query.offset(offset).limit(limit)

        result = await session.execute(query)
        todos = result.scalars().all()
        return todos

    @staticmethod
    async def update_todo(*, session: AsyncSession, todo_id: uuid.UUID, user_id: uuid.UUID, todo_update: TodoUpdate) -> Optional[Todo]:
        """
        Update a todo for a user
        """
        todo = await session.get(Todo, todo_id)

        if not todo:
            return None

        # Check if todo belongs to the user
        if todo.user_id != user_id:
            raise AuthorizationException(detail="You don't have permission to update this todo")

        # Update fields
        update_data = todo_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            if hasattr(todo, field):
                setattr(todo, field, value)

        session.add(todo)
        await session.commit()
        await session.refresh(todo)

        return todo

    @staticmethod
    async def delete_todo(*, session: AsyncSession, todo_id: uuid.UUID, user_id: uuid.UUID) -> bool:
        """
        Delete a todo for a user
        """
        todo = await session.get(Todo, todo_id)

        if not todo:
            return False

        # Check if todo belongs to the user
        if todo.user_id != user_id:
            raise AuthorizationException(detail="You don't have permission to delete this todo")

        session.delete(todo)
        await session.commit()
        return True

    @staticmethod
    async def get_todos_count(*, session: AsyncSession, user_id: uuid.UUID, completed: Optional[bool] = None) -> int:
        """
        Get count of todos for a user with optional filtering
        """
        # Create count query based on filtering criteria
        if completed is not None:
            count_query = select(func.count(Todo.id)).where(
                Todo.user_id == user_id,
                Todo.completed == completed
            )
        else:
            count_query = select(func.count(Todo.id)).where(Todo.user_id == user_id)

        result = await session.execute(count_query)
        count = result.scalar_one()
        return count