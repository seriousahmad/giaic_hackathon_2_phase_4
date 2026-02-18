from fastapi import HTTPException, status
from typing import Optional


class BaseCustomException(HTTPException):
    """Base class for custom exceptions"""
    def __init__(self, detail: str = None, headers: Optional[dict] = None):
        super().__init__(status_code=self.status_code, detail=detail, headers=headers)


class AuthenticationException(BaseCustomException):
    """Exception for authentication-related errors"""
    status_code = status.HTTP_401_UNAUTHORIZED


class AuthorizationException(BaseCustomException):
    """Exception for authorization-related errors"""
    status_code = status.HTTP_403_FORBIDDEN


class ResourceNotFoundException(BaseCustomException):
    """Exception for when a resource is not found"""
    status_code = status.HTTP_404_NOT_FOUND

    def __init__(self, resource_type: str, resource_id: str = None):
        detail = f"{resource_type} not found"
        if resource_id:
            detail += f" with id: {resource_id}"
        super().__init__(detail=detail)


class DuplicateResourceException(BaseCustomException):
    """Exception for when a resource already exists"""
    status_code = status.HTTP_409_CONFLICT

    def __init__(self, resource_type: str, field: str, value: str):
        detail = f"{resource_type} with {field}: {value} already exists"
        super().__init__(detail=detail)


class ValidationException(BaseCustomException):
    """Exception for validation errors"""
    status_code = status.HTTP_422_UNPROCESSABLE_ENTITY


class InternalServerException(BaseCustomException):
    """Exception for internal server errors"""
    status_code = status.HTTP_500_INTERNAL_SERVER_ERROR


# Error handlers for FastAPI
def register_error_handlers(app):
    """Register error handlers for the FastAPI application"""

    @app.exception_handler(AuthenticationException)
    async def handle_authentication_exception(request, exc):
        return {
            "success": False,
            "error": {
                "code": "AUTH_001",
                "message": str(exc.detail)
            }
        }

    @app.exception_handler(AuthorizationException)
    async def handle_authorization_exception(request, exc):
        return {
            "success": False,
            "error": {
                "code": "AUTH_002",
                "message": str(exc.detail)
            }
        }

    @app.exception_handler(ResourceNotFoundException)
    async def handle_resource_not_found_exception(request, exc):
        return {
            "success": False,
            "error": {
                "code": "RESOURCE_NOT_FOUND",
                "message": str(exc.detail)
            }
        }

    @app.exception_handler(DuplicateResourceException)
    async def handle_duplicate_resource_exception(request, exc):
        return {
            "success": False,
            "error": {
                "code": "DUPLICATE_RESOURCE",
                "message": str(exc.detail)
            }
        }

    @app.exception_handler(ValidationException)
    async def handle_validation_exception(request, exc):
        return {
            "success": False,
            "error": {
                "code": "VALIDATION_ERROR",
                "message": str(exc.detail)
            }
        }