from fastapi import APIRouter, Depends, HTTPException, status, BackgroundTasks
from sqlmodel import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.session import get_session
from app.models.user import User, UserCreate, UserPublic
from app.services.user_service import UserService
from app.auth.jwt import create_access_token, create_refresh_token
from app.auth.password import validate_and_hash_password
from app.auth.oauth import OAuthService, OAuthProvider
from app.auth.middleware import get_current_user
from datetime import timedelta
from typing import Dict, Any
from pydantic import BaseModel


router = APIRouter()


class RegisterRequest(BaseModel):
    email: str
    password: str
    name: str


class RegisterResponse(BaseModel):
    success: bool
    data: Dict[str, Any]


class LoginRequest(BaseModel):
    email: str
    password: str


class LoginResponse(BaseModel):
    success: bool
    data: Dict[str, Any]


class OAuthCallbackRequest(BaseModel):
    provider: str
    provider_token: str


class OAuthCallbackResponse(BaseModel):
    success: bool
    data: Dict[str, Any]


class LogoutResponse(BaseModel):
    success: bool


@router.post("/register", response_model=RegisterResponse)
async def register(
    register_request: RegisterRequest,
    session: AsyncSession = Depends(get_session)
) -> RegisterResponse:
    """
    Register a new user
    """
    try:
        # Validate and hash password
        hashed_password = validate_and_hash_password(register_request.password)

        # Create user object
        user_create = UserCreate(
            email=register_request.email,
            name=register_request.name,
            password=hashed_password  # This will be replaced with hashed password
        )

        # Create user with hashed password directly
        user = User(
            email=user_create.email,
            name=user_create.name,
            hashed_password=hashed_password,
            provider="email"
        )

        # Check if user already exists using async operations
        result = await session.execute(
            select(User).where(User.email == user_create.email)
        )
        existing_user = result.first()

        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="User with this email already exists"
            )

        session.add(user)
        await session.commit()
        await session.refresh(user)

        # Create access token
        access_token_expires = timedelta(minutes=15)
        access_token = create_access_token(
            data={"sub": str(user.id), "email": user.email},
            expires_delta=access_token_expires
        )

        # Create refresh token
        refresh_token_expires = timedelta(days=7)
        refresh_token = create_refresh_token(
            data={"sub": str(user.id), "email": user.email},
            expires_delta=refresh_token_expires
        )

        return RegisterResponse(
            success=True,
            data={
                "user": {
                    "id": str(user.id),
                    "email": user.email,
                    "name": user.name,
                    "provider": user.provider,
                    "created_at": user.created_at.isoformat() if user.created_at else None,
                    "updated_at": user.updated_at.isoformat() if user.updated_at else None
                },
                "token": access_token
            }
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Registration failed"
        )


@router.post("/login", response_model=LoginResponse)
async def login(
    login_request: LoginRequest,
    session: AsyncSession = Depends(get_session)
) -> LoginResponse:
    """
    Login a user
    """
    user = await UserService.authenticate_user(
        session=session,
        email=login_request.email,
        password=login_request.password
    )

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password"
        )

    # Create access token
    access_token_expires = timedelta(minutes=15)
    access_token = create_access_token(
        data={"sub": str(user.id), "email": user.email},
        expires_delta=access_token_expires
    )

    # Create refresh token
    refresh_token_expires = timedelta(days=7)
    refresh_token = create_refresh_token(
        data={"sub": str(user.id), "email": user.email},
        expires_delta=refresh_token_expires
    )

    return LoginResponse(
        success=True,
        data={
            "user": {
                "id": str(user.id),
                "email": user.email,
                "name": user.name,
                "provider": user.provider,
                "created_at": user.created_at.isoformat() if user.created_at else None,
                "updated_at": user.updated_at.isoformat() if user.updated_at else None
            },
            "token": access_token
        }
    )


@router.post("/oauth/callback", response_model=OAuthCallbackResponse)
async def oauth_callback(
    oauth_request: OAuthCallbackRequest,
    session: AsyncSession = Depends(get_session)
) -> OAuthCallbackResponse:
    """
    Handle OAuth callback from providers
    """
    try:
        # Validate provider
        if oauth_request.provider not in ["google", "github"]:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid OAuth provider"
            )

        provider_enum = OAuthProvider(oauth_request.provider)

        # Create or get user from OAuth provider
        user = await OAuthService.create_or_get_oauth_user(
            session=session,
            provider=provider_enum,
            provider_token=oauth_request.provider_token
        )

        # Create access token
        access_token_expires = timedelta(minutes=15)
        access_token = create_access_token(
            data={"sub": str(user.id), "email": user.email},
            expires_delta=access_token_expires
        )

        return OAuthCallbackResponse(
            success=True,
            data={
                "user": {
                    "id": str(user.id),
                    "email": user.email,
                    "name": user.name,
                    "provider": user.provider,
                    "created_at": user.created_at.isoformat() if user.created_at else None,
                    "updated_at": user.updated_at.isoformat() if user.updated_at else None
                },
                "token": access_token
            }
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"OAuth login failed: {str(e)}"
        )


@router.post("/logout", response_model=LogoutResponse)
async def logout(
    current_user: Dict = Depends(get_current_user),
    session: AsyncSession = Depends(get_session)
) -> LogoutResponse:
    """
    Logout a user
    """
    # In a real implementation, you might want to invalidate the token
    # For now, we just return success
    return LogoutResponse(success=True)