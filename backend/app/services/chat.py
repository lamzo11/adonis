from backend.app.intelligence.provider import LLMProvider
from backend.app.memory.conversation import ConversationManager


class ChatService:
    def __init__(
        self,
        llm: LLMProvider,
        conversation_manager: ConversationManager
    ):
        self.llm = llm
        self.conversation_manager = conversation_manager

    async def send_message(
        self,
        conversation_id: str,
        message: str
    ) -> str:
        history = self.conversation_manager.get_history(
            conversation_id
        )

        messages = history + [
            {"role": "user", "content": message}
        ]

        answer = await self.llm.chat(messages)

        self.conversation_manager.add_message(
            conversation_id,
            "user",
            message
        )

        self.conversation_manager.add_message(
            conversation_id,
            "assistant",
            answer
        )

        return answer
