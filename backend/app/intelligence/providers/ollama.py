import httpx

from backend.app.core.config import Settings


class OllamaProvider:
    def __init__(self, settings: Settings):
        self.base_url = settings.ollama_url
        self.model = settings.model

    async def chat(self, messages: list[dict[str, str]]) -> str:
        async with httpx.AsyncClient(timeout=120.0) as client:
            response = await client.post(
                f"{self.base_url}/api/chat",
                json={
                    "model": self.model,
                    "messages": messages,
                    "stream": False
                }
            )

            response.raise_for_status()

            result = response.json()
            return result["message"]["content"]
