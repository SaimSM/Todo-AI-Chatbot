from datetime import datetime
from typing import Optional

from sqlmodel import Field
from sqlmodel import SQLModel


class TodoTask(SQLModel, table=True):
    """Represents a single todo task for a user."""

    id: Optional[int] = Field(default=None, primary_key=True)
    description: str
    is_complete: bool = False
    user_id: str = Field(index=True)  # Foreign Key to User.id (username)
    created_at: datetime = Field(default_factory=datetime.utcnow)
