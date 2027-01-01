from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    conversation_id: str
    message: str = Field(min_length=1, max_length=10000)


class ChatResponse(BaseModel):
    conversation_id: str
    response: str


class ConversationResponse(BaseModel):
    conversation_id: str


class ConversationSummary(BaseModel):
    conversation_id: str
    title: str
    created_at: str
    updated_at: str


class RenameConversationRequest(BaseModel):
    title: str = Field(min_length=1, max_length=200)
