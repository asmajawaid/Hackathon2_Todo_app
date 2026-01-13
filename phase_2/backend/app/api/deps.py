"""Dependency Injection Functions for FastAPI."""

from fastapi import Depends, HTTPException, status, Request
from typing import Generator
from sqlalchemy.ext.asyncio import AsyncSession
from ..database.connection import AsyncSessionLocal
from ..utils.jwt_utils import verify_token, get_user_id_from_token


async def get_db_session() -> Generator[AsyncSession, None, None]:
    """
    Get database session as a dependency.

    Yields:
        AsyncSession: Database session for the request
    """
    async with AsyncSessionLocal() as session:
        yield session


def get_current_user(request: Request):
    """
    Get current user from JWT token in the request.

    Args:
        request: FastAPI request object

    Returns:
        user_id: The user ID extracted from the JWT token

    Raises:
        HTTPException: If no valid token is provided or token is invalid
    """
    token = None
    auth_header = request.headers.get("Authorization")

    if auth_header and auth_header.startswith("Bearer "):
        token = auth_header.split(" ")[1]

    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authorization token is missing",
            headers={"WWW-Authenticate": "Bearer"},
        )

    user_id = get_user_id_from_token(token)

    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return user_id