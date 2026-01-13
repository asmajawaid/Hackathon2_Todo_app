"""Custom Exception Handlers for the Application."""

from fastapi import HTTPException, status
from ..constants import (
    UNAUTHORIZED_ACCESS_MESSAGE, FORBIDDEN_ACCESS_MESSAGE,
    TASK_NOT_FOUND_MESSAGE, INTERNAL_SERVER_ERROR_MESSAGE,
    INVALID_TOKEN_ERROR_CODE, INSUFFICIENT_PERMISSIONS_ERROR_CODE,
    RESOURCE_NOT_FOUND_ERROR_CODE, INTERNAL_ERROR_CODE
)


class TodoException(HTTPException):
    """Base exception class for todo application."""

    def __init__(self, status_code: int, detail: str, error_code: str):
        super().__init__(status_code=status_code, detail=detail)
        self.error_code = error_code


class UnauthorizedException(TodoException):
    """Exception raised when user is not authorized."""

    def __init__(self, detail: str = UNAUTHORIZED_ACCESS_MESSAGE):
        super().__init__(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=detail,
            error_code=INVALID_TOKEN_ERROR_CODE
        )


class ForbiddenException(TodoException):
    """Exception raised when user has insufficient permissions."""

    def __init__(self, detail: str = FORBIDDEN_ACCESS_MESSAGE):
        super().__init__(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=detail,
            error_code=INSUFFICIENT_PERMISSIONS_ERROR_CODE
        )


class ResourceNotFoundException(TodoException):
    """Exception raised when a requested resource is not found."""

    def __init__(self, detail: str = TASK_NOT_FOUND_MESSAGE):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=detail,
            error_code=RESOURCE_NOT_FOUND_ERROR_CODE
        )


class InternalServerErrorException(TodoException):
    """Exception raised when an internal server error occurs."""

    def __init__(self, detail: str = INTERNAL_SERVER_ERROR_MESSAGE):
        super().__init__(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=detail,
            error_code=INTERNAL_ERROR_CODE
        )