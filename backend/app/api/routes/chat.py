import httpx

from fastapi import APIRouter, Depends, HTTPException

from backend.app.api.schemas.chat import ChatRequest, ChatResponse
from backend.app.core.security import verify_api_token
from backend.app.intelligence.dependencies import get_llm_provider
from backend.app.intelligence.provider import LLMProvider
from backend.app.memory.conversation import ConversationManager
from backend.app.memory.dependencies import get_conversation_manager


router = APIRouter(
    prefix="/chat",
    tags=["Chat"],
    dependencies=[Depends(verify_api_token)]
)


@router.post("", response_model=ChatResponse)
async def chat(
    request: ChatRequest,
    llm: LLMProvider = Depends(get_llm_provider),
    conversation_manager: ConversationManager = Depends(
        get_conversation_manager
    )
):
    try:
        history = conversation_manager.get_history(
            request.conversation_id
        )

        messages = history + [
            {"role": "user", "content": request.message}
        ]

        answer = await llm.chat(messages)

        conversation_manager.add_message(
            request.conversation_id,
            "user",
            request.message
        )

        conversation_manager.add_message(
            request.conversation_id,
            "assistant",
            answer
        )

        return ChatResponse(
            conversation_id=request.conversation_id,
            response=answer
        )

    except KeyError:
        raise HTTPException(
            status_code=404,
            detail="Conversation not found"
        )

    except httpx.HTTPError as error:
        raise HTTPException(
            status_code=503,
            detail=f"LLM provider unavailable: {error}"
        )
