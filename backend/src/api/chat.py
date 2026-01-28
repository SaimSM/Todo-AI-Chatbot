from typing import Annotated

from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException
from fastapi import Path
from fastapi import status
from sqlmodel import Session

from backend.src.agent.core import Agent
from backend.src.auth.dependencies import get_current_active_user
from backend.src.database import get_session
from backend.src.exceptions.api_exceptions import Forbidden
from backend.src.models.user import User
from backend.src.services.conversation_service import ConversationService

chat_router = APIRouter()


class ChatMessagePayload:
    """Request payload for the chat endpoint."""

    def __init__(self, message: str, conversation_id: str = None):
        self.message = message
        self.conversation_id = conversation_id


@chat_router.post("/{user_id}/chat")
async def chat_with_bot(
    user_id: Annotated[str, Path(..., description="The ID of the user")],
    payload: ChatMessagePayload,
    current_user: Annotated[User, Depends(get_current_active_user)],
    session: Annotated[Session, Depends(get_session)],
):
    """Handles chat messages from the user, processes them with the AI agent,
    and returns the agent's response.

    Args:
        user_id: The ID of the user initiating the chat.
        payload: The chat message payload (message content, conversation ID).
        current_user: The authenticated user object.
        session: Database session.

    Returns:
        A dictionary containing the assistant's response, invoked tools metadata,
        and the conversation ID.
    """
    if current_user.id != user_id:
        raise Forbidden("User not authorized to access this resource.")

    conversation_service = ConversationService(session)
    conversation = None

    if payload.conversation_id:
        conversation = conversation_service.get_conversation(payload.conversation_id)
        if not conversation or conversation.user_id != user_id:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Conversation not found or not owned by user",
            )
    else:
        conversation = conversation_service.create_conversation(user_id=user_id)

    # Persist user message
    conversation_service.add_message(conversation.id, "user", payload.message)

    # Load history for agent (only for the current request context,
    # not persistent agent state)
    messages_history = conversation_service.get_messages(conversation.id)
    agent_messages = [
        {"role": msg.sender, "content": msg.content} for msg in messages_history
    ]

    agent = Agent(session=session, user_id=user_id, messages=agent_messages)
    result = agent.process_message(user_message=payload.message)

    # Persist assistant response and tool calls
    conversation_service.add_message(conversation.id, "assistant", result["response"])
    # TODO: Optionally persist invoked_tools metadata as part of the message
    # or a separate record

    return {
        "response": result["response"],
        "invoked_tools": result["invoked_tools"],
        "conversation_id": conversation.id,
    }
