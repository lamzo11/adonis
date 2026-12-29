
from fastapi import FastAPI

from backend.app.api.routes.chat import router as chat_router
from backend.app.api.routes.conversations import router as conversations_router


app = FastAPI(
    title="Adonis",
    description="Local-first personal AI assistant",
    version="0.2.0"
)

app.include_router(conversations_router)
app.include_router(chat_router)

@app.get("/health")
async def health():
    return {"status": "online", "assistant": "Adonis"}
