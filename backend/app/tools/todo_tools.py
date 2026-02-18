from typing import Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession
from sqlmodel import select
from datetime import datetime
import uuid

from .base_tool import BaseTool, ToolParameter
from ..models.todo import Todo
from ..database.session import get_session


class AddTaskTool(BaseTool):
    """Tool to add a new task for the user"""

    def __init__(self):
        super().__init__(
            name="add_task",
            description="Create a new task for the authenticated user",
            parameters=[
                ToolParameter(
                    name="title",
                    type="string",
                    description="Task title",
                    required=True
                ),
                ToolParameter(
                    name="description",
                    type="string",
                    description="Task description (optional)",
                    required=False
                )
            ]
        )

    async def _execute(self, db: AsyncSession, user_id: str, **kwargs) -> Dict[str, Any]:
        title = kwargs.get('title')
        description = kwargs.get('description', '')

        # Create a new todo item
        # Note: user_id is likely a string from JWT, but Todo expects UUID
        # In a real implementation, we would convert or verify the user exists
        new_todo = Todo(
            user_id=user_id,  # This may need conversion in actual implementation
            title=title,
            description=description,
            completed=False
            # Priority, tags, due_date, recurrence_pattern have defaults
        )

        # Add to database
        db.add(new_todo)
        await db.commit()
        await db.refresh(new_todo)

        return {
            "success": True,
            "task_id": new_todo.id,
            "message": f"Task '{title}' created successfully"
        }


class ListTasksTool(BaseTool):
    """Tool to list tasks for the user"""

    def __init__(self):
        super().__init__(
            name="list_tasks",
            description="Retrieve tasks for the authenticated user",
            parameters=[
                ToolParameter(
                    name="status",
                    type="string",
                    description='Filter by status ("all", "pending", "completed")',
                    required=False
                )
            ]
        )

    async def _execute(self, db: AsyncSession, user_id: str, **kwargs) -> Dict[str, Any]:
        status_filter = kwargs.get('status', 'all')

        # Build query with user isolation
        query = select(Todo).where(Todo.user_id == user_id)

        if status_filter == "pending":
            query = query.where(Todo.completed == False)
        elif status_filter == "completed":
            query = query.where(Todo.completed == True)

        # Execute query
        result = await db.execute(query)
        todos = result.scalars().all()

        # Format tasks
        tasks = []
        for todo in todos:
            tasks.append({
                "id": str(todo.id),  # Convert UUID to string for JSON serialization
                "title": todo.title,
                "completed": todo.completed,
                "created_at": todo.created_at.isoformat() if todo.created_at else None,
                "priority": getattr(todo, 'priority', 'Medium'),  # Include priority if available
                "due_date": todo.due_date.isoformat() if hasattr(todo, 'due_date') and todo.due_date else None
            })

        return {
            "success": True,
            "tasks": tasks,
            "count": len(tasks),
            "message": f"Retrieved {len(tasks)} tasks"
        }


class UpdateTaskTool(BaseTool):
    """Tool to update an existing task"""

    def __init__(self):
        super().__init__(
            name="update_task",
            description="Modify existing task properties",
            parameters=[
                ToolParameter(
                    name="task_id",
                    type="integer",
                    description="Task identifier to update",
                    required=True
                ),
                ToolParameter(
                    name="title",
                    type="string",
                    description="New task title (optional)",
                    required=False
                ),
                ToolParameter(
                    name="completed",
                    type="boolean",
                    description="New completion status (optional)",
                    required=False
                )
            ]
        )

    async def _execute(self, db: AsyncSession, user_id: str, **kwargs) -> Dict[str, Any]:
        task_id = kwargs.get('task_id')
        new_title = kwargs.get('title')
        new_completed = kwargs.get('completed')

        try:
            # Convert task_id to UUID for comparison with Todo model
            task_uuid = uuid.UUID(task_id) if isinstance(task_id, str) else task_id
        except ValueError:
            return {
                "success": False,
                "error": "Invalid task ID format",
                "message": "Invalid task ID format"
            }

        # Find the task owned by the user
        query = select(Todo).where(Todo.id == task_uuid, Todo.user_id == user_id)
        result = await db.execute(query)
        todo = result.scalar_one_or_none()

        if not todo:
            return {
                "success": False,
                "error": "Task not found or does not belong to user",
                "message": "Task not found or access denied"
            }

        # Update the task
        if new_title is not None:
            todo.title = new_title
        if new_completed is not None:
            todo.completed = new_completed
        todo.updated_at = datetime.utcnow()

        await db.commit()
        await db.refresh(todo)

        return {
            "success": True,
            "task": {
                "id": str(todo.id),  # Convert UUID to string
                "title": todo.title,
                "completed": todo.completed
            },
            "message": "Task updated successfully"
        }


class DeleteTaskTool(BaseTool):
    """Tool to delete a task"""

    def __init__(self):
        super().__init__(
            name="delete_task",
            description="Remove a task from user's list",
            parameters=[
                ToolParameter(
                    name="task_id",
                    type="integer",
                    description="Task identifier to delete",
                    required=True
                )
            ]
        )

    async def _execute(self, db: AsyncSession, user_id: str, **kwargs) -> Dict[str, Any]:
        task_id = kwargs.get('task_id')

        try:
            # Convert task_id to UUID for comparison with Todo model
            task_uuid = uuid.UUID(task_id) if isinstance(task_id, str) else task_id
        except ValueError:
            return {
                "success": False,
                "error": "Invalid task ID format",
                "message": "Invalid task ID format"
            }

        # Find the task owned by the user
        query = select(Todo).where(Todo.id == task_uuid, Todo.user_id == user_id)
        result = await db.execute(query)
        todo = result.scalar_one_or_none()

        if not todo:
            return {
                "success": False,
                "error": "Task not found or does not belong to user",
                "message": "Task not found or access denied"
            }

        # Delete the task
        await db.delete(todo)
        await db.commit()

        return {
            "success": True,
            "message": "Task deleted successfully"
        }


class GetUserEmailTool(BaseTool):
    """Tool to get the user's email address"""

    def __init__(self):
        super().__init__(
            name="get_user_email",
            description="Retrieve authenticated user's email address",
            parameters=[]
        )

    async def _execute(self, user_id: str, **kwargs) -> Dict[str, Any]:
        # In a real implementation, this would fetch the user's email from the database
        # For now, we'll return a generic message indicating which user ID was used
        return {
            "success": True,
            "email": f"{user_id}@example.com",  # Placeholder - in real implementation would fetch actual email
            "message": f"User ID: {user_id}"
        }


# Create instances of all tools
add_task_tool = AddTaskTool()
list_tasks_tool = ListTasksTool()
update_task_tool = UpdateTaskTool()
delete_task_tool = DeleteTaskTool()
get_user_email_tool = GetUserEmailTool()


# Collect all tools for registration
ALL_TOOLS = [
    add_task_tool,
    list_tasks_tool,
    update_task_tool,
    delete_task_tool,
    get_user_email_tool
]


def get_tool_by_name(name: str):
    """Helper function to get a tool instance by its name"""
    for tool in ALL_TOOLS:
        if tool.name == name:
            return tool
    return None