import pytest

from backend.app.memory.conversation import ConversationManager
from backend.app.services.chat import ChatService
from backend.app.memory.repositories.sqlite import SQLiteConversationRepository

class FakeLLMProvider:
    def __init__(self):
        self.received_messages = []

    async def chat(self, messages: list[dict[str, str]]) -> str:
        self.received_messages = messages
        return f"Mock response: {messages[-1]['content']}"


class FailingLLMProvider:
    async def chat(self, messages: list[dict[str, str]]) -> str:
        raise RuntimeError("LLM provider failed")


@pytest.mark.anyio
async def test_send_message_stores_conversation_history(tmp_path):
    # Arrange
    llm = FakeLLMProvider()
    repository = SQLiteConversationRepository(
        tmp_path / "test_adonis.db"
    )
    conversation_manager = ConversationManager(repository)

    conversation_id = conversation_manager.create_conversation()

    service = ChatService(
        llm=llm,
        conversation_manager=conversation_manager
    )

    # Act
    response = await service.send_message(
        conversation_id=conversation_id,
        message="Hello Adonis"
    )

    # Assert
    assert response == "Mock response: Hello Adonis"

    assert llm.received_messages == [
        {"role": "user", "content": "Hello Adonis"}
    ]

    assert conversation_manager.get_history(conversation_id) == [
        {"role": "user", "content": "Hello Adonis"},
        {"role": "assistant", "content": "Mock response: Hello Adonis"}
    ]


@pytest.mark.anyio
async def test_send_message_does_not_store_history_when_provider_fails(tmp_path):
    # Arrange
    llm = FailingLLMProvider()
    repository = SQLiteConversationRepository(
        tmp_path / "test_adonis.db"
    )
    conversation_manager = ConversationManager(repository)

    conversation_id = conversation_manager.create_conversation()

    conversation_manager.add_message(
        conversation_id, "user", "Previous question"
    )
    conversation_manager.add_message(
        conversation_id, "assistant", "Previous answer"
    )

    previous_history = conversation_manager.get_history(conversation_id).copy()

    service = ChatService(
        llm=llm,
        conversation_manager=conversation_manager
    )

    # Act & Assert
    with pytest.raises(RuntimeError, match="LLM provider failed"):
        await service.send_message(
            conversation_id=conversation_id,
            message="Another question"
        )

    assert conversation_manager.get_history(conversation_id) == previous_history


@pytest.mark.anyio
async def test_send_message_includes_previous_conversation_history(tmp_path):
    # Arrange
    llm = FakeLLMProvider()
    repository = SQLiteConversationRepository(
        tmp_path / "test_adonis.db"
    )
    conversation_manager = ConversationManager(repository)

    conversation_id = conversation_manager.create_conversation()

    service = ChatService(
        llm=llm,
        conversation_manager=conversation_manager
    )

    # First exchange
    await service.send_message(
        conversation_id=conversation_id,
        message="Hello Adonis"
    )

    # Second exchange
    await service.send_message(
        conversation_id=conversation_id,
        message="How are you?"
    )

    # Assert
    assert llm.received_messages == [
        {"role": "user", "content": "Hello Adonis"},
        {"role": "assistant", "content": "Mock response: Hello Adonis"},
        {"role": "user", "content": "How are you?"}
    ]


@pytest.mark.anyio
async def test_conversations_are_isolated(tmp_path):
    # Arrange
    llm = FakeLLMProvider()
    repository = SQLiteConversationRepository(
        tmp_path / "test_adonis.db"
    )
    conversation_manager = ConversationManager(repository)

    conversation_a = conversation_manager.create_conversation()
    conversation_b = conversation_manager.create_conversation()

    service = ChatService(
        llm=llm,
        conversation_manager=conversation_manager
    )

    # Act
    await service.send_message(
        conversation_id=conversation_a,
        message="Hello from conversation A"
    )

    await service.send_message(
        conversation_id=conversation_b,
        message="Hello from conversation B"
    )

    # Assert
    assert llm.received_messages == [
        {"role": "user", "content": "Hello from conversation B"}
    ]

    assert conversation_manager.get_history(conversation_a) == [
        {"role": "user", "content": "Hello from conversation A"},
        {"role": "assistant", "content": "Mock response: Hello from conversation A"}
    ]

    assert conversation_manager.get_history(conversation_b) == [
        {"role": "user", "content": "Hello from conversation B"},
        {"role": "assistant", "content": "Mock response: Hello from conversation B"}
    ]
