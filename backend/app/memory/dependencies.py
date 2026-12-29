from backend.app.memory.conversation import ConversationManager


conversation_manager = ConversationManager()


def get_conversation_manager() -> ConversationManager:
    return conversation_manager
