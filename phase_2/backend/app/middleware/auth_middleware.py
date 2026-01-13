"""JWT Authentication Middleware for FastAPI."""

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse
from ..utils.jwt_utils import verify_token


class JWTAuthMiddleware(BaseHTTPMiddleware):
    """
    Middleware to handle JWT authentication for requests.
    Attaches user information to the request state if token is valid.
    """

    async def dispatch(self, request: Request, call_next):
        # Extract JWT from Authorization header
        auth_header = request.headers.get("Authorization")

        if auth_header and auth_header.startswith("Bearer "):
            token = auth_header.split(" ")[1]
            payload = verify_token(token)

            if payload:
                # Attach user info to request
                request.state.user_id = payload.get("user_id")
                request.state.token_payload = payload
            else:
                # Invalid token - return 401
                return JSONResponse(
                    status_code=401,
                    content={"detail": "Could not validate credentials", "error_code": "INVALID_TOKEN"}
                )
        else:
            # No token provided
            request.state.user_id = None

        response = await call_next(request)
        return response