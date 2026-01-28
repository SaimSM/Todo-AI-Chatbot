from typing import Optional

from sqlmodel import Field
from sqlmodel import SQLModel


class User(SQLModel, table=True):
    """Represents a user in the system."""

    id: Optional[str] = Field(None, primary_key=True)
    username: str = Field(index=True, unique=True)
    hashed_password: str
