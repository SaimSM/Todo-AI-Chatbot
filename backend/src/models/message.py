from datetime import datetime
from typing import Optional

from sqlmodel import Field
from sqlmodel import SQLModel


class Message(SQLModel, table=True):
    """Represents a single message within a conversation."""

    id: Optional[int] = Field(default=None, primary_key=True)
    conversation_id: str = Field(index=True)  # Foreign Key to Conversation.id
    sender: str  # "user" or "assistant"
    content: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
