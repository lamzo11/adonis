import httpx

from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel, Field

from backend.app.core.security import verify_api_token

from backend.app.intelligence.dependencies import get_llm_provider
from backend.app.intelligence.provider import LLMProvider

from backend.app.memory.conversation import ConversationManager


app = FastAPI(
    title="Adonis",
    description="Local-first personal AI assistant",
    version="0.2.0"
)

conversation_manager = ConversationManager()


class ChatRequest(BaseModel):
    conversation_id: str
    message: str = Field(min_length=1, max_length=10000)


class ChatResponse(BaseModel):
    conversation_id: str
    response: str


class ConversationResponse(BaseModel):
    conversation_id: str


@app.get("/health")
async def health():
    return {"status": "online", "assistant": "Adonis"}


@app.post("/conversations", response_model=ConversationResponse, dependencies=[Depends(verify_api_token)])
async def create_conversation():
    conversation_id = conversation_manager.create_conversation()

    return ConversationResponse(
        conversation_id=conversation_id
    )


@app.get("/conversations/{conversation_id}", dependencies=[Depends(verify_api_token)])
async def get_conversation(conversation_id: str):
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


@app.delete("/conversations/{conversation_id}", dependencies=[Depends(verify_api_token)])
async def delete_conversation(conversation_id: str):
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


@app.post("/chat", response_model=ChatResponse, dependencies=[Depends(verify_api_token)])
async def chat(
    request: ChatRequest,
    llm: LLMProvider = Depends(get_llm_provider)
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
