from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.session import get_session
from app.models.todo import TodoCreate, TodoUpdate, TodoPublic
from app.services.todo_service import TodoService
from app.auth.middleware import get_current_user
from app.utils.exceptions import ResourceNotFoundException, AuthorizationException
from typing import Dict, Any, List, Optional, Union
from pydantic import BaseModel
import uuid


router = APIRouter()


class TodoResponse(BaseModel):
    success: bool
    data: Dict[str, Any]


class TodoListResponse(BaseModel):
    success: bool
    data: Dict[str, Any]


class TodoCreateRequest(BaseModel):
    title: str
    description: Optional[str] = None
    priority: str = "Medium"
    tags: Union[str, List[str]] = "[]"  # Can be string or list from frontend
    due_date: Optional[str] = None  # Will be converted to datetime
    recurrence_pattern: Optional[str] = None


class TodoUpdateRequest(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None
    priority: Optional[str] = None
    tags: Optional[Union[str, List[str]]] = None
    due_date: Optional[str] = None
    recurrence_pattern: Optional[str] = None


@router.get("/", response_model=TodoListResponse)
async def get_todos(
    current_user: Dict = Depends(get_current_user),
    session: AsyncSession = Depends(get_session),
    completed: bool = Query(None, description="Filter by completion status"),
    limit: int = Query(10, ge=1, le=100, description="Number of items to return"),
    offset: int = Query(0, ge=0, description="Number of items to skip")
) -> TodoListResponse:
    """
    Get all todos for the current user
    """
    user_id = uuid.UUID(current_user["user_id"])

    todos = await TodoService.get_todos_by_user(
        session=session,
        user_id=user_id,
        completed=completed,
        limit=limit,
        offset=offset
    )

    total = await TodoService.get_todos_count(
        session=session,
        user_id=user_id,
        completed=completed
    )

    import json

    return TodoListResponse(
        success=True,
        data={
            "todos": [
                {
                    "id": str(todo.id),
                    "title": todo.title,
                    "description": todo.description,
                    "completed": todo.completed,
                    "priority": todo.priority,
                    "tags": json.loads(todo.tags) if todo.tags else [],
                    "due_date": todo.due_date.isoformat() if todo.due_date else None,
                    "recurrence_pattern": todo.recurrence_pattern,
                    "user_id": str(todo.user_id),
                    "created_at": todo.created_at.isoformat() if todo.created_at else None,
                    "updated_at": todo.updated_at.isoformat() if todo.updated_at else None
                } for todo in todos
            ],
            "total": total,
            "limit": limit,
            "offset": offset
        }
    )


@router.post("/", response_model=TodoResponse)
async def create_todo(
    todo_create: TodoCreateRequest,
    current_user: Dict = Depends(get_current_user),
    session: AsyncSession = Depends(get_session)
) -> TodoResponse:
    """
    Create a new todo for the current user
    """
    user_id = uuid.UUID(current_user["user_id"])

    from datetime import datetime
    import json

    # Convert due_date string to datetime object if provided
    due_date_obj = None
    if todo_create.due_date:
        try:
            due_date_obj = datetime.fromisoformat(todo_create.due_date.replace('Z', '+00:00'))
        except ValueError:
            # If parsing fails, try alternative formats
            try:
                due_date_obj = datetime.strptime(todo_create.due_date.split('.')[0], '%Y-%m-%dT%H:%M:%S')
            except ValueError:
                due_date_obj = None

    # Handle tags: if it's a list from the frontend, convert to JSON string for storage
    tags_str = todo_create.tags
    if isinstance(tags_str, list):
        tags_str = json.dumps(tags_str)
    elif isinstance(tags_str, str):
        # Validate it's a proper JSON string
        try:
            parsed = json.loads(tags_str)
            if not isinstance(parsed, list):
                tags_str = json.dumps([])
        except json.JSONDecodeError:
            tags_str = json.dumps([])

    todo_create_obj = TodoCreate(
        title=todo_create.title,
        description=todo_create.description,
        completed=False,  # Default to not completed
        priority=todo_create.priority,
        tags=tags_str,
        due_date=due_date_obj,
        recurrence_pattern=todo_create.recurrence_pattern
    )

    todo = await TodoService.create_todo(
        session=session,
        user_id=user_id,
        todo_create=todo_create_obj
    )

    # Convert tags back to list for response to match frontend expectations
    try:
        tags_list = json.loads(todo.tags)
    except json.JSONDecodeError:
        tags_list = []

    return TodoResponse(
        success=True,
        data={
            "todo": {
                "id": str(todo.id),
                "title": todo.title,
                "description": todo.description,
                "completed": todo.completed,
                "priority": todo.priority,
                "tags": tags_list,
                "due_date": todo.due_date.isoformat() if todo.due_date else None,
                "recurrence_pattern": todo.recurrence_pattern,
                "user_id": str(todo.user_id),
                "created_at": todo.created_at.isoformat() if todo.created_at else None,
                "updated_at": todo.updated_at.isoformat() if todo.updated_at else None
            }
        }
    )


@router.get("/{todo_id}", response_model=TodoResponse)
async def get_todo(
    todo_id: uuid.UUID,
    current_user: Dict = Depends(get_current_user),
    session: AsyncSession = Depends(get_session)
) -> TodoResponse:
    """
    Get a specific todo by ID
    """
    user_id = uuid.UUID(current_user["user_id"])

    todo = await TodoService.get_todo_by_id(
        session=session,
        todo_id=todo_id,
        user_id=user_id
    )

    if not todo:
        raise ResourceNotFoundException("Todo", str(todo_id))

    import json

    return TodoResponse(
        success=True,
        data={
            "todo": {
                "id": str(todo.id),
                "title": todo.title,
                "description": todo.description,
                "completed": todo.completed,
                "priority": todo.priority,
                "tags": json.loads(todo.tags) if todo.tags else [],
                "due_date": todo.due_date.isoformat() if todo.due_date else None,
                "recurrence_pattern": todo.recurrence_pattern,
                "user_id": str(todo.user_id),
                "created_at": todo.created_at.isoformat() if todo.created_at else None,
                "updated_at": todo.updated_at.isoformat() if todo.updated_at else None
            }
        }
    )


@router.put("/{todo_id}", response_model=TodoResponse)
async def update_todo(
    todo_id: uuid.UUID,
    todo_update: TodoUpdateRequest,
    current_user: Dict = Depends(get_current_user),
    session: AsyncSession = Depends(get_session)
) -> TodoResponse:
    """
    Update a specific todo
    """
    user_id = uuid.UUID(current_user["user_id"])

    import json

    # Handle tags: if it's a list from the frontend, convert to JSON string for storage
    update_data = todo_update.dict(exclude_unset=True)
    if 'tags' in update_data and isinstance(update_data['tags'], list):
        update_data['tags'] = json.dumps(update_data['tags'])
    elif 'tags' in update_data and isinstance(update_data['tags'], str):
        # Validate it's a proper JSON string
        try:
            parsed = json.loads(update_data['tags'])
            if not isinstance(parsed, list):
                update_data['tags'] = json.dumps([])
        except json.JSONDecodeError:
            update_data['tags'] = json.dumps([])

    todo_update_obj = TodoUpdate(**update_data)

    updated_todo = await TodoService.update_todo(
        session=session,
        todo_id=todo_id,
        user_id=user_id,
        todo_update=todo_update_obj
    )

    if not updated_todo:
        raise ResourceNotFoundException("Todo", str(todo_id))

    # Convert tags back to list for response to match frontend expectations
    try:
        tags_list = json.loads(updated_todo.tags)
    except json.JSONDecodeError:
        tags_list = []

    return TodoResponse(
        success=True,
        data={
            "todo": {
                "id": str(updated_todo.id),
                "title": updated_todo.title,
                "description": updated_todo.description,
                "completed": updated_todo.completed,
                "priority": updated_todo.priority,
                "tags": tags_list,
                "due_date": updated_todo.due_date.isoformat() if updated_todo.due_date else None,
                "recurrence_pattern": updated_todo.recurrence_pattern,
                "user_id": str(updated_todo.user_id),
                "created_at": updated_todo.created_at.isoformat() if updated_todo.created_at else None,
                "updated_at": updated_todo.updated_at.isoformat() if updated_todo.updated_at else None
            }
        }
    )


@router.delete("/{todo_id}")
async def delete_todo(
    todo_id: uuid.UUID,
    current_user: Dict = Depends(get_current_user),
    session: AsyncSession = Depends(get_session)
) -> Dict[str, bool]:
    """
    Delete a specific todo
    """
    user_id = uuid.UUID(current_user["user_id"])

    success = await TodoService.delete_todo(
        session=session,
        todo_id=todo_id,
        user_id=user_id
    )

    if not success:
        raise ResourceNotFoundException("Todo", str(todo_id))

    return {"success": True}