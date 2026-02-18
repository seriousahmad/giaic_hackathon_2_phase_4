from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from app.database.session import get_session
from app.models.user import UserUpdate, UserPublic
from app.services.user_service import UserService
from app.auth.middleware import get_current_user
from app.utils.exceptions import ResourceNotFoundException
from typing import Dict, Any
from pydantic import BaseModel
import uuid


router = APIRouter()


class UserResponse(BaseModel):
    success: bool
    data: Dict[str, Any]


class UpdateUserRequest(BaseModel):
    name: str = None
    email: str = None


@router.get("/me", response_model=UserResponse)
async def get_current_user_profile(
    current_user: Dict = Depends(get_current_user),
    session: Session = Depends(get_session)
) -> UserResponse:
    """
    Get current user's profile
    """
    user_id = uuid.UUID(current_user["user_id"])

    user = await UserService.get_user_by_id(
        session=session,
        user_id=user_id
    )

    if not user:
        raise ResourceNotFoundException("User", str(user_id))

    return UserResponse(
        success=True,
        data={
            "user": {
                "id": str(user.id),
                "email": user.email,
                "name": user.name,
                "provider": user.provider,
                "created_at": user.created_at.isoformat() if user.created_at else None,
                "updated_at": user.updated_at.isoformat() if user.updated_at else None
            }
        }
    )


@router.put("/me", response_model=UserResponse)
async def update_current_user_profile(
    update_request: UpdateUserRequest,
    current_user: Dict = Depends(get_current_user),
    session: Session = Depends(get_session)
) -> UserResponse:
    """
    Update current user's profile
    """
    user_id = uuid.UUID(current_user["user_id"])

    # Create update object with only provided fields
    update_data = update_request.dict(exclude_unset=True)

    if not update_data:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No fields to update"
        )

    user_update = UserUpdate(**update_data)

    updated_user = await UserService.update_user(
        session=session,
        user_id=user_id,
        user_update=user_update
    )

    if not updated_user:
        raise ResourceNotFoundException("User", str(user_id))

    return UserResponse(
        success=True,
        data={
            "user": {
                "id": str(updated_user.id),
                "email": updated_user.email,
                "name": updated_user.name,
                "provider": updated_user.provider,
                "created_at": updated_user.created_at.isoformat() if updated_user.created_at else None,
                "updated_at": updated_user.updated_at.isoformat() if updated_user.updated_at else None
            }
        }
    )