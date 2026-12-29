
import pytest
from fastapi.testclient import TestClient

from backend.app.memory.dependencies import conversation_manager
from backend.app import main
from backend.app.core.config import get_settings
from backend.app.intelligence.dependencies import get_llm_provider


class FakeLLMProvider:
    async def chat(self, messages: list[dict[str, str]]) -> str:
        return f"Mock response: {messages[-1]['content']}"


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setenv("ADONIS_API_TOKEN", "test-secret-token")

    get_settings.cache_clear()
    conversation_manager.conversations.clear()

    main.app.dependency_overrides[get_llm_provider] = (
        lambda: FakeLLMProvider()
    )

    with TestClient(main.app) as test_client:
        yield test_client

    main.app.dependency_overrides.clear()
    conversation_manager.conversations.clear()
    get_settings.cache_clear()


@pytest.fixture
def auth_headers():
    return {"Authorization": "Bearer test-secret-token"}
