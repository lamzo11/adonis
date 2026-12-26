from uuid import uuid4


class ConversationManager:
    def __init__(self):
        self.conversations: dict[str, list[dict[str, str]]] = {}

    def create_conversation(self) -> str:
        conversation_id = str(uuid4())

        self.conversations[conversation_id] = []

        return conversation_id

    def get_history(self, conversation_id: str) -> list[dict[str, str]]:
        if conversation_id not in self.conversations:
            raise KeyError("Conversation not found")

        return self.conversations[conversation_id]

    def add_message(self, conversation_id: str, role: str, content: str):
        history = self.get_history(conversation_id)

        history.append({
            "role": role,
            "content": content
        })

    def delete_conversation(self, conversation_id: str):
        if conversation_id not in self.conversations:
            raise KeyError("Conversation not found")

        del self.conversations[conversation_id]

