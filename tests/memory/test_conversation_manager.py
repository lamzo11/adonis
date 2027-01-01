from backend.app.memory.conversation import ConversationManager
from backend.app.memory.repositories.sqlite import SQLiteConversationRepository


def test_manager_lists_conversations(tmp_path):
    repository = SQLiteConversationRepository(
        tmp_path / "test.db"
    )
    manager = ConversationManager(repository)

    conversation_id = manager.create_conversation()

    conversations = manager.list_conversations()

    assert len(conversations) == 1
    assert conversations[0]["id"] == conversation_id
    assert conversations[0]["title"] == "New conversation"


def test_manager_renames_conversation(tmp_path):
    repository = SQLiteConversationRepository(
        tmp_path / "test.db"
    )
    manager = ConversationManager(repository)

    conversation_id = manager.create_conversation()

    manager.rename_conversation(
        conversation_id,
        "Project discussion"
    )

    conversations = manager.list_conversations()

    assert conversations[0]["title"] == "Project discussion"
