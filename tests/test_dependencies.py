from backend.app.core.config import Settings
from backend.app.intelligence.dependencies import get_llm_provider
from backend.app.intelligence.providers.ollama import OllamaProvider


def test_get_llm_provider_uses_settings():
    settings = Settings(
        _env_file=None,
        ollama_url="http://test-ollama:11434",
        model="qwen3:4b",
        api_token="test-token"
    )

    provider = get_llm_provider(settings)

    assert isinstance(provider, OllamaProvider)
    assert provider.base_url == "http://test-ollama:11434"
    assert provider.model == "qwen3:4b"
