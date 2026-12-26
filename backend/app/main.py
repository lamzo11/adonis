import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from backend.app.intelligence.providers.ollama import OllamaProvider


app = FastAPI(
    title="Adonis",
    description="Local-first personal AI assistant",
    version="0.1.0"
)

llm = OllamaProvider()


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=10000)


class ChatResponse(BaseModel):
    response: str


@app.get("/health")
async def health():
    return {"status": "online", "assistant": "Adonis"}


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        messages = [
            {"role": "user", "content": request.message}
        ]

        answer = await llm.chat(messages)

        return ChatResponse(response=answer)

    except httpx.HTTPError as error:
        raise HTTPException(
            status_code=503,
            detail=f"LLM provider unavailable: {error}"
        )


