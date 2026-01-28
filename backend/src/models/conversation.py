from datetime import datetime
from typing import Optional
from uuid import uuid4

from sqlmodel import Field
from sqlmodel import SQLModel


class Conversation(SQLModel, table=True):
    """Represents a conversation thread between a user and the chatbot."""

    id: Optional[str] = Field(default_factory=lambda: str(uuid4()), primary_key=True)
    user_id: str = Field(index=True)  # Foreign Key to User.id (username)
    created_at: datetime = Field(default_factory=datetime.utcnow)
