from typing import List
from typing import Optional

from sqlmodel import select
from sqlmodel import Session

from backend.src.models.conversation import Conversation
from backend.src.models.message import Message


class ConversationService:
    """Manages CRUD operations for conversations and messages in the database."""

    def __init__(self, session: Session):
        self.session = session

    def create_conversation(self, user_id: str) -> Conversation:
        """Creates a new conversation for a given user."""
        conversation = Conversation(user_id=user_id)
        self.session.add(conversation)
        self.session.commit()
        self.session.refresh(conversation)
        return conversation

    def get_conversation(self, conversation_id: str) -> Optional[Conversation]:
        """Retrieves a conversation by its ID.

        Optimization hint: Ensure `id` is indexed for fast lookups.
        """
        conversation = self.session.exec(
            select(Conversation).where(Conversation.id == conversation_id)
        ).first()
        return conversation

    def get_user_conversations(self, user_id: str) -> List[Conversation]:
        """Retrieves all conversations for a specific user.

        Optimization hint: For a large number of conversations, consider pagination
        or indexing `user_id`.
        """
        conversations = self.session.exec(
            select(Conversation).where(Conversation.user_id == user_id)
        ).all()
        return conversations

    def add_message(self, conversation_id: str, sender: str, content: str) -> Message:
        """Adds a new message to a conversation."""
        message = Message(
            conversation_id=conversation_id, sender=sender, content=content
        )
        self.session.add(message)
        self.session.commit()
        self.session.refresh(message)
        return message

    def get_messages(self, conversation_id: str) -> List[Message]:
        """Retrieves all messages for a given conversation, ordered by creation time.

        Optimization hint: Ensure `conversation_id` and `created_at` are indexed
        for efficient message retrieval and ordering. For very long conversations,
        consider pagination.
        """
        messages = self.session.exec(
            select(Message)
            .where(Message.conversation_id == conversation_id)
            .order_by(Message.created_at)
        ).all()
        return messages