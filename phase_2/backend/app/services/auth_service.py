"""Authentication Service Layer for Business Logic."""

from datetime import datetime, timedelta
from typing import Optional
from passlib.context import CryptContext
from ..utils.jwt_utils import create_access_token
from ..config import settings


class AuthService:
    """Service class to handle authentication-related business logic."""

    pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

    @staticmethod
    def verify_password(plain_password: str, hashed_password: str) -> bool:
        """
        Verify a plain password against a hashed password.

        Args:
            plain_password: Plain text password to verify
            hashed_password: Hashed password to compare against

        Returns:
            True if passwords match, False otherwise
        """
        return AuthService.pwd_context.verify(plain_password, hashed_password)

    @staticmethod
    def get_password_hash(password: str) -> str:
        """
        Generate a hash for a plain password.

        Args:
            password: Plain text password to hash

        Returns:
            Hashed password string
        """
        return AuthService.pwd_context.hash(password)

    @staticmethod
    async def authenticate_user(username: str, password: str) -> Optional[str]:
        """
        Authenticate a user by username and password.

        Args:
            username: Username of the user to authenticate
            password: Plain text password to verify

        Returns:
            User ID if authentication is successful, None otherwise
        """
        # In a real implementation, this would check the database
        # For this implementation, we'll just return a user ID if password is valid
        # In practice, you would retrieve the user from the database and verify the password
        # This is a simplified implementation for demonstration purposes
        if password:  # Simplified check
            # Create a JWT token for the authenticated user
            user_data = {"user_id": username, "sub": username}
            token = create_access_token(
                data=user_data,
                expires_delta=timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
            )
            return token
        return None