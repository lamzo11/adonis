import pytest
import sqlite3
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


def test_existing_database_is_migrated(tmp_path):

    database_path = tmp_path / "legacy.db"

    # Simulate the old database schema.
    with sqlite3.connect(database_path) as connection:
        connection.execute("""
            CREATE TABLE conversations (
                id TEXT PRIMARY KEY,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.execute("""
            INSERT INTO conversations (id)
            VALUES ('existing-conversation')
        """)

    # Initializing the repository should apply pending migrations.
    SQLiteConversationRepository(database_path)

    with sqlite3.connect(database_path) as connection:
        columns = {
            row[1]
            for row in connection.execute(
                "PRAGMA table_info(conversations)"
            )
        }

        conversation = connection.execute(
            """
            SELECT id, title, created_at, updated_at
            FROM conversations
            WHERE id = ?
            """,
            ("existing-conversation",)
        ).fetchone()

    assert {"id", "title", "created_at", "updated_at"} <= columns
    assert conversation is not None
    assert conversation[0] == "existing-conversation"
    assert conversation[1] == "New conversation"
    assert conversation[2] == conversation[3]


def test_migrations_are_not_applied_twice(tmp_path):

    database_path = tmp_path / "idempotency.db"

    # First initialization applies the migration.
    repository = SQLiteConversationRepository(database_path)
    repository.create_conversation("test-conversation")

    # Second initialization must skip the already-applied migration.
    SQLiteConversationRepository(database_path)

    with sqlite3.connect(database_path) as connection:
        applied_versions = connection.execute(
            "SELECT version FROM schema_migrations"
        ).fetchall()

        conversation = connection.execute(
            "SELECT id, title FROM conversations WHERE id = ?",
            ("test-conversation",)
        ).fetchone()

    assert applied_versions == [("v001",)]
    assert conversation == ("test-conversation", "New conversation")


def test_list_conversations(tmp_path):
    repository = SQLiteConversationRepository(
        tmp_path / "test.db"
    )

    repository.create_conversation("conversation-1")
    repository.create_conversation("conversation-2")

    conversations = repository.list_conversations()

    assert len(conversations) == 2
    assert conversations[0]["id"] in {
        "conversation-1",
        "conversation-2"
    }
    assert all(
        conversation["title"] == "New conversation"
        for conversation in conversations
    )
    assert all(
        conversation["created_at"]
        for conversation in conversations
    )
    assert all(
        conversation["updated_at"]
        for conversation in conversations
    )

def test_rename_conversation(tmp_path):
    repository = SQLiteConversationRepository(
        tmp_path / "test.db"
    )

    repository.create_conversation("conversation-1")
    repository.rename_conversation(
        "conversation-1",
        "My first conversation"
    )

    conversations = repository.list_conversations()

    assert conversations[0]["title"] == "My first conversation"


def test_rename_nonexistent_conversation_raises_error(tmp_path):
    repository = SQLiteConversationRepository(
        tmp_path / "test.db"
    )

    with pytest.raises(KeyError, match="Conversation not found"):
        repository.rename_conversation(
            "unknown-id",
            "New title"
        )


def test_add_message_updates_conversation_timestamp(tmp_path):
    repository = SQLiteConversationRepository(
        tmp_path / "test.db"
    )

    repository.create_conversation("conversation-1")

    with sqlite3.connect(tmp_path / "test.db") as connection:
        connection.execute(
            """
            UPDATE conversations
            SET updated_at = '2000-01-01 00:00:00'
            WHERE id = ?
            """,
            ("conversation-1",)
        )

    repository.add_message(
        "conversation-1",
        "user",
        "Hello Adonis!"
    )

    conversation = repository.list_conversations()[0]

    assert conversation["updated_at"] != "2000-01-01 00:00:00"
