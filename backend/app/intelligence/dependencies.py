
from fastapi import Depends

from backend.app.core.config import Settings, get_settings
from backend.app.intelligence.provider import LLMProvider
from backend.app.intelligence.providers.ollama import OllamaProvider


def get_llm_provider(
    settings: Settings = Depends(get_settings)
) -> LLMProvider:
    return OllamaProvider(settings)
