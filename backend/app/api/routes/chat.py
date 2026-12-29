import httpx

from fastapi import APIRouter, Depends, HTTPException

from backend.app.api.schemas.chat import ChatRequest, ChatResponse
from backend.app.core.security import verify_api_token
from backend.app.services.chat import ChatService
from backend.app.services.dependencies import get_chat_service


router = APIRouter(
    prefix="/chat",
    tags=["Chat"],
    dependencies=[Depends(verify_api_token)]
)


@router.post("", response_model=ChatResponse)
async def chat(
    request: ChatRequest,
    chat_service: ChatService = Depends(get_chat_service)
):
    try:
        answer = await chat_service.send_message(
            conversation_id=request.conversation_id,
            message=request.message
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
