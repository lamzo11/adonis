import pytest
from backend.app.memory.repositories.sqlite import SQLiteConversationRepository


def test_create_conversation(tmp_path):
    # Arrange
    database_path = tmp_path / "test_adonis.db"
    repository = SQLiteConversationRepository(database_path)

    conversation_id = "test-conversation-123"

    # Act
    repository.create_conversation(conversation_id)

    # Assert
    assert repository.get_messages(conversation_id) == []
    assert database_path.exists()


def test_add_and_get_messages(tmp_path):
    # Arrange
    database_path = tmp_path / "test_adonis.db"
    repository = SQLiteConversationRepository(database_path)

    conversation_id = "test-conversation-123"
    repository.create_conversation(conversation_id)

    # Act
    repository.add_message(
        conversation_id,
        "user",
        "Hello Adonis"
    )

    repository.add_message(
        conversation_id,
        "assistant",
        "Hello! How can I help?"
    )

    # Assert
    assert repository.get_messages(conversation_id) == [
        {"role": "user", "content": "Hello Adonis"},
        {"role": "assistant", "content": "Hello! How can I help?"}
    ]


def test_get_messages_raises_error_for_unknown_conversation(tmp_path):
    database_path = tmp_path / "test_adonis.db"
    repository = SQLiteConversationRepository(database_path)

    with pytest.raises(KeyError, match="Conversation not found"):
        repository.get_messages("unknown-conversation")


def test_add_message_raises_error_for_unknown_conversation(tmp_path):
    database_path = tmp_path / "test_adonis.db"
    repository = SQLiteConversationRepository(database_path)

    with pytest.raises(KeyError, match="Conversation not found"):
        repository.add_message(
            "unknown-conversation",
            "user",
            "Hello Adonis"
        )


def test_delete_conversation(tmp_path):
    # Arrange
    database_path = tmp_path / "test_adonis.db"
    repository = SQLiteConversationRepository(database_path)

    conversation_id = "test-conversation-123"
    repository.create_conversation(conversation_id)

    repository.add_message(
        conversation_id,
        "user",
        "Hello Adonis"
    )

    # Act
    repository.delete_conversation(conversation_id)

    # Assert
    with pytest.raises(KeyError, match="Conversation not found"):
        repository.get_messages(conversation_id)


def test_delete_unknown_conversation_raises_error(tmp_path):
    database_path = tmp_path / "test_adonis.db"
    repository = SQLiteConversationRepository(database_path)

    with pytest.raises(KeyError, match="Conversation not found"):
        repository.delete_conversation("unknown-conversation")


def test_conversation_persists_across_repository_instances(tmp_path):
    # Arrange
    database_path = tmp_path / "test_adonis.db"

    first_repository = SQLiteConversationRepository(database_path)

    conversation_id = "persistent-conversation-123"
    first_repository.create_conversation(conversation_id)

    first_repository.add_message(
        conversation_id,
        "user",
        "Remember this message."
    )

    # Act
    second_repository = SQLiteConversationRepository(database_path)

    # Assert
    assert second_repository.get_messages(conversation_id) == [
        {
            "role": "user",
            "content": "Remember this message."
        }
    ]
