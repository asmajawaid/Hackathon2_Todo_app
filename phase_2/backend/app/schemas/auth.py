"""Pydantic Models for Authentication API Requests/Responses."""

from pydantic import BaseModel
from typing import Optional


class Token(BaseModel):
    """Response model for JWT token."""
    access_token: str
    token_type: str


class TokenData(BaseModel):
    """Model for token data."""
    username: Optional[str] = None


class User(BaseModel):
    """Model for user data."""
    username: str
    email: Optional[str] = None
    full_name: Optional[str] = None
    disabled: Optional[bool] = None


class UserInDB(User):
    """Model for user data in database."""
    hashed_password: str