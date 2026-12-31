from typing import Protocol


class ConversationRepository(Protocol):
    def create_conversation(self, conversation_id: str) -> None:
        ...

    def get_messages(
        self,
        conversation_id: str
    ) -> list[dict[str, str]]:
        ...

    def add_message(
        self,
        conversation_id: str,
        role: str,
        content: str
    ) -> None:
        ...

    def delete_conversation(self, conversation_id: str) -> None:
        ...
