from abc import ABC, abstractmethod
from typing import Any, Dict, Optional
from pydantic import BaseModel


class ToolParameter(BaseModel):
    """Represents a parameter for a tool"""
    name: str
    type: str
    description: str
    required: bool = True


class BaseTool(ABC):
    """Abstract base class for all tools"""

    def __init__(self, name: str, description: str, parameters: list[ToolParameter]):
        self.name = name
        self.description = description
        self.parameters = parameters

    @abstractmethod
    async def _execute(self, **kwargs) -> Dict[str, Any]:
        """
        Execute the tool with the given parameters.
        This should be implemented by subclasses.
        """
        pass

    async def execute(self, user_id: str, **kwargs) -> Dict[str, Any]:
        """
        Execute the tool with user validation and error handling.

        Args:
            user_id: ID of the user requesting the tool execution
            **kwargs: Tool-specific parameters

        Returns:
            Dictionary with result of tool execution
        """
        try:
            # Validate required parameters are provided
            for param in self.parameters:
                if param.required and param.name not in kwargs:
                    return {
                        "success": False,
                        "error": f"Missing required parameter: {param.name}",
                        "message": f"Missing required parameter: {param.name}"
                    }

            # Validate user_id is provided
            if not user_id:
                return {
                    "success": False,
                    "error": "User ID is required for tool execution",
                    "message": "Authentication required"
                }

            # Add user_id to kwargs for use by specific tools
            kwargs['user_id'] = user_id

            # Execute the tool-specific logic
            result = await self._execute(**kwargs)

            # Add metadata to result
            result["tool_name"] = self.name
            result["success"] = True

            return result

        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": f"An error occurred while executing the tool: {str(e)}"
            }

    def get_schema(self) -> Dict[str, Any]:
        """
        Get the JSON schema representation of this tool for AI models.
        """
        return {
            "name": self.name,
            "description": self.description,
            "parameters": {
                "type": "object",
                "properties": {
                    param.name: {
                        "type": param.type,
                        "description": param.description
                    } for param in self.parameters
                },
                "required": [param.name for param in self.parameters if param.required]
            }
        }