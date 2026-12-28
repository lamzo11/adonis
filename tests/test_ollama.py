import pytest

import asyncio

import httpx
from backend.app.core.config import Settings

from backend.app.intelligence.providers.ollama import OllamaProvider

def test_ollama_provider_returns_assistant_response(monkeypatch):
    original_async_client = httpx.AsyncClient

    def mock_handler(request):
        assert request.method == "POST"
        assert request.url.path == "/api/chat"

        request_data = __import__("json").loads(request.content)

        assert request_data["model"] == "qwen3:4b"
        assert request_data["stream"] is False
        assert request_data["messages"] == [
            {"role": "user", "content": "Hello Adonis"}
        ]

        return httpx.Response(
            200,
            json={
                "message": {
                    "role": "assistant",
                    "content": "Hello! How can I help?"
                }
            }
        )

    transport = httpx.MockTransport(mock_handler)

    def mock_async_client(*args, **kwargs):
        return original_async_client(
            *args,
            transport=transport,
            **kwargs
        )

    monkeypatch.setattr(
        "backend.app.intelligence.providers.ollama.httpx.AsyncClient",
        mock_async_client
    )

    settings = Settings(
        _env_file=None,
        ollama_url="http://test-ollama:11434",
        model="qwen3:4b",
        api_token="test-token"
    )

    provider = OllamaProvider(settings)

    result = asyncio.run(
        provider.chat([
            {"role": "user", "content": "Hello Adonis"}
        ])
    )

    assert result == "Hello! How can I help?"



def test_ollama_provider_raises_error_on_http_failure(monkeypatch):
    original_async_client = httpx.AsyncClient

    def mock_handler(request):
        return httpx.Response(500, text="Internal Server Error")

    transport = httpx.MockTransport(mock_handler)

    def mock_async_client(*args, **kwargs):
        return original_async_client(
            *args,
            transport=transport,
            **kwargs
        )

    monkeypatch.setattr(
        "backend.app.intelligence.providers.ollama.httpx.AsyncClient",
        mock_async_client
    )

    settings = Settings(
        _env_file=None,
        ollama_url="http://test-ollama:11434",
        model="qwen3:4b",
        api_token="test-token"
    )

    provider = OllamaProvider(settings)

    with pytest.raises(httpx.HTTPStatusError):
        asyncio.run(
            provider.chat([
                {"role": "user", "content": "Hello Adonis"}
            ])
        )
