from uuid import uuid4

from backend.app.memory.repositories.base import ConversationRepository


class ConversationManager:
    def __init__(self, repository: ConversationRepository):
        self.repository = repository

    def create_conversation(self) -> str:
        conversation_id = str(uuid4())

        self.repository.create_conversation(conversation_id)

        return conversation_id

    def get_history(self, conversation_id: str) -> list[dict[str, str]]:
        return self.repository.get_messages(conversation_id)

    def add_message(self, conversation_id: str, role: str, content: str) -> None:
        self.repository.add_message(conversation_id, role, content)

    def delete_conversation(self, conversation_id: str) -> None:
        self.repository.delete_conversation(conversation_id)

    def list_conversations(self) -> list[dict[str, str]]:
        return self.repository.list_conversations()

    def rename_conversation(
        self,
        conversation_id: str,
        title: str
    ) -> None:
        self.repository.rename_conversation(conversation_id, title)
