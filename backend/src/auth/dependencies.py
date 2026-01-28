from typing import Annotated

from fastapi import Depends
from fastapi import HTTPException
from fastapi import status
from fastapi.security import OAuth2PasswordBearer
from sqlmodel import select
from sqlmodel import Session

from backend.src.auth.jwt import verify_access_token
from backend.src.database import get_session
from backend.src.models.user import User

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/token")  # Updated tokenUrl


async def get_current_user(
    token: Annotated[str, Depends(oauth2_scheme)],
    session: Annotated[Session, Depends(get_session)],
):
    """Retrieves the current authenticated user from the JWT token.

    Raises HTTPException if authentication fails.
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    payload = verify_access_token(token, credentials_exception)
    username = payload.get("sub")
    if username is None:
        raise credentials_exception
    user = session.exec(select(User).where(User.username == username)).first()
    if user is None:
        raise credentials_exception
    return user


async def get_current_active_user(
    current_user: Annotated[User, Depends(get_current_user)],
):
    """Ensures the current user is active. (Placeholder for additional checks)."""
    # Additional checks if needed, e.g., user.is_active
    return current_user
