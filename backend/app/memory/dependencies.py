from backend.app.core.config import get_settings
from backend.app.memory.conversation import ConversationManager
from backend.app.memory.repositories.sqlite import SQLiteConversationRepository


settings = get_settings()

repository = SQLiteConversationRepository(settings.database_path)

conversation_manager = ConversationManager(repository)


def get_conversation_manager() -> ConversationManager:
    return conversation_manager
