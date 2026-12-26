import os

import httpx


class OllamaProvider:
    def __init__(self):
        self.base_url = os.getenv(
            "ADONIS_OLLAMA_URL",
            "http://localhost:11434"
        )
        self.model = os.getenv(
            "ADONIS_MODEL",
            "qwen3:4b"
        )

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

