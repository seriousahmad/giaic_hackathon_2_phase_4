from typing import Dict, Optional
from app.models.user import User, UserCreate
from sqlmodel import select
from sqlmodel import Session
from app.services.user_service import UserService
from enum import Enum
import httpx


class OAuthProvider(str, Enum):
    GOOGLE = "google"
    GITHUB = "github"


class OAuthService:
    @staticmethod
    async def get_google_user_info(access_token: str) -> Dict:
        """
        Get user info from Google using access token
        """
        async with httpx.AsyncClient() as client:
            response = await client.get(
                "https://www.googleapis.com/oauth2/v2/userinfo",
                headers={"Authorization": f"Bearer {access_token}"}
            )
            response.raise_for_status()
            return response.json()

    @staticmethod
    async def get_github_user_info(access_token: str) -> Dict:
        """
        Get user info from GitHub using access token
        """
        async with httpx.AsyncClient() as client:
            response = await client.get(
                "https://api.github.com/user",
                headers={"Authorization": f"token {access_token}"}
            )
            response.raise_for_status()
            return response.json()

    @staticmethod
    async def create_or_get_oauth_user(
        *, session: Session, provider: OAuthProvider, provider_token: str
    ) -> User:
        """
        Create or get user from OAuth provider
        """
        # Get user info from provider
        if provider == OAuthProvider.GOOGLE:
            user_info = await OAuthService.get_google_user_info(provider_token)
            email = user_info.get("email")
            name = user_info.get("name", "")
            provider_id = user_info.get("id")
        elif provider == OAuthProvider.GITHUB:
            user_info = await OAuthService.get_github_user_info(provider_token)
            email = user_info.get("email") or user_info.get("login") + "@github.com"
            name = user_info.get("name", user_info.get("login", ""))
            provider_id = str(user_info.get("id"))
        else:
            raise ValueError(f"Unsupported OAuth provider: {provider}")

        # Check if user already exists with this provider_id
        existing_user = session.exec(
            select(User).where(
                (User.provider == provider.value) & (User.provider_id == provider_id)
            )
        ).first()

        if existing_user:
            return existing_user

        # Check if user exists with this email
        existing_user_by_email = session.exec(
            select(User).where(User.email == email)
        ).first()

        if existing_user_by_email:
            # Update existing user with provider info
            existing_user_by_email.provider = provider.value
            existing_user_by_email.provider_id = provider_id
            session.add(existing_user_by_email)
            session.commit()
            session.refresh(existing_user_by_email)
            return existing_user_by_email

        # Create new user
        user_create = UserCreate(
            email=email,
            name=name,
            password=""  # Empty password for OAuth users
        )

        # Create user without password validation since it's an OAuth user
        user = User(
            email=user_create.email,
            name=user_create.name,
            provider=provider.value,
            provider_id=provider_id
        )

        session.add(user)
        session.commit()
        session.refresh(user)

        return user