import pytest
from fastapi.testclient import TestClient

from backend.app import main
from backend.app.core.config import get_settings
from backend.app.intelligence.dependencies import get_llm_provider
from backend.app.memory.conversation import ConversationManager
from backend.app.memory.dependencies import get_conversation_manager
from backend.app.memory.repositories.sqlite import SQLiteConversationRepository


class FakeLLMProvider:
    async def chat(self, messages: list[dict[str, str]]) -> str:
        return f"Mock response: {messages[-1]['content']}"


@pytest.fixture
def client(monkeypatch, tmp_path):
    monkeypatch.setenv("ADONIS_API_TOKEN", "test-secret-token")

    get_settings.cache_clear()

    repository = SQLiteConversationRepository(
        tmp_path / "test_adonis.db"
    )
    test_conversation_manager = ConversationManager(repository)

    main.app.dependency_overrides[get_llm_provider] = (
        lambda: FakeLLMProvider()
    )

    main.app.dependency_overrides[get_conversation_manager] = (
        lambda: test_conversation_manager
    )

    with TestClient(main.app) as test_client:
        yield test_client

    main.app.dependency_overrides.clear()
    get_settings.cache_clear()


@pytest.fixture
def auth_headers():
    return {"Authorization": "Bearer test-secret-token"}
