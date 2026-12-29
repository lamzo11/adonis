from fastapi import Depends

from backend.app.intelligence.dependencies import get_llm_provider
from backend.app.intelligence.provider import LLMProvider
from backend.app.memory.conversation import ConversationManager
from backend.app.memory.dependencies import get_conversation_manager
from backend.app.services.chat import ChatService


def get_chat_service(
    llm: LLMProvider = Depends(get_llm_provider),
    conversation_manager: ConversationManager = Depends(
        get_conversation_manager
    )
) -> ChatService:
    return ChatService(
        llm=llm,
        conversation_manager=conversation_manager
    )
