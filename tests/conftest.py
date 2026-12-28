
import pytest
from fastapi.testclient import TestClient

from backend.app import main
from backend.app.core.config import get_settings


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setenv("ADONIS_API_TOKEN", "test-secret-token")

    get_settings.cache_clear()
    main.conversation_manager.conversations.clear()

    async def fake_chat(messages):
        return f"Mock response: {messages[-1]['content']}"

    monkeypatch.setattr(main.llm, "chat", fake_chat)

    with TestClient(main.app) as test_client:
        yield test_client

    main.conversation_manager.conversations.clear()
    get_settings.cache_clear()


@pytest.fixture
def auth_headers():
    return {"Authorization": "Bearer test-secret-token"}
