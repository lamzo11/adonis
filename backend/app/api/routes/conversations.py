from fastapi import APIRouter, Depends, HTTPException

from backend.app.api.schemas.chat import (
    ConversationResponse,
    ConversationSummary,
    RenameConversationRequest,
)

from backend.app.core.security import verify_api_token
from backend.app.memory.conversation import ConversationManager
from backend.app.memory.dependencies import get_conversation_manager


router = APIRouter(
    prefix="/conversations",
    tags=["Conversations"],
    dependencies=[Depends(verify_api_token)]
)


@router.post("", response_model=ConversationResponse)
async def create_conversation(
    conversation_manager: ConversationManager = Depends(
        get_conversation_manager
    )
):
    conversation_id = conversation_manager.create_conversation()

    return ConversationResponse(
        conversation_id=conversation_id
    )


@router.get("", response_model=list[ConversationSummary])
async def list_conversations(
    conversation_manager: ConversationManager = Depends(
        get_conversation_manager
    )
):
    conversations = conversation_manager.list_conversations()

    return [
        {
            "conversation_id": conversation["id"],
            "title": conversation["title"],
            "created_at": conversation["created_at"],
            "updated_at": conversation["updated_at"]
        }
        for conversation in conversations
    ]


@router.patch("/{conversation_id}")
async def rename_conversation(
    conversation_id: str,
    request: RenameConversationRequest,
    conversation_manager: ConversationManager = Depends(
        get_conversation_manager
    )
):
    try:
        conversation_manager.rename_conversation(
            conversation_id,
            request.title
        )

        return {
            "message": "Conversation renamed",
            "conversation_id": conversation_id,
            "title": request.title
        }

    except KeyError:
        raise HTTPException(
            status_code=404,
            detail="Conversation not found"
        )


@router.get("/{conversation_id}")
async def get_conversation(
    conversation_id: str,
    conversation_manager: ConversationManager = Depends(
        get_conversation_manager
    )
):
    try:
        history = conversation_manager.get_history(conversation_id)

        return {
            "conversation_id": conversation_id,
            "messages": history
        }

    except KeyError:
        raise HTTPException(
            status_code=404,
            detail="Conversation not found"
        )


@router.delete("/{conversation_id}")
async def delete_conversation(
    conversation_id: str,
    conversation_manager: ConversationManager = Depends(
        get_conversation_manager
    )
):
    try:
        conversation_manager.delete_conversation(conversation_id)

        return {
            "message": "Conversation deleted",
            "conversation_id": conversation_id
        }

    except KeyError:
        raise HTTPException(
            status_code=404,
            detail="Conversation not found"
        )
