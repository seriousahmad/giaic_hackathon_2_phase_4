from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from typing import Dict, Any
import uuid

from ..auth.jwt import verify_token
from ..utils.exceptions import AuthorizationException


security = HTTPBearer()


def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)) -> Dict[str, Any]:
    """
    Get current user from JWT token for chat endpoints
    """
    try:
        token = credentials.credentials
        payload = verify_token(token)

        # Extract user information from token
        user_id = payload.get("sub")
        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Could not validate credentials"
            )

        # Additional claims can be extracted here as needed
        user_info = {
            "user_id": user_id,
            "email": payload.get("email", ""),
            "username": payload.get("username", ""),
            "is_active": payload.get("is_active", True)
        }

        return user_info
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Could not validate credentials: {str(e)}"
        )


def validate_user_isolation(user_id: str, requested_user_id: str) -> bool:
    """
    Validate that the authenticated user can access resources belonging to requested_user_id

    Args:
        user_id: The ID of the authenticated user
        requested_user_id: The ID of the user whose resources are being accessed

    Returns:
        True if user is authorized, raises exception if not
    """
    # Check if the authenticated user ID matches the requested user ID
    if str(user_id) != str(requested_user_id):
        raise AuthorizationException(
            detail="Access denied: You don't have permission to access this resource"
        )

    return True


def validate_user_id_format(user_id: str) -> bool:
    """
    Validate that the user ID is in the correct format

    Args:
        user_id: The user ID to validate

    Returns:
        True if valid, raises exception if not
    """
    try:
        # Try to parse as UUID - this handles both string representations and actual UUIDs
        uuid.UUID(user_id) if isinstance(user_id, str) else user_id
        return True
    except (ValueError, TypeError):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid user ID format"
        )


def get_user_from_token(token: str) -> Dict[str, Any]:
    """
    Extract user information from JWT token (helper function)
    """
    payload = verify_token(token)

    user_id = payload.get("sub")
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials"
        )

    return {
        "user_id": str(user_id),
        "email": payload.get("email", ""),
        "username": payload.get("username", ""),
        "is_active": payload.get("is_active", True)
    }