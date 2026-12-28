import httpx

from backend.app import main
from backend.app.intelligence.dependencies import get_llm_provider


def test_provider_failure_returns_503(client, auth_headers):
    conversation_id = create_conversation(client, auth_headers)

    class FailingLLMProvider:
        async def chat(self, messages: list[dict[str, str]]) -> str:
            raise httpx.ConnectError("Ollama unavailable")

    main.app.dependency_overrides[get_llm_provider] = (
        lambda: FailingLLMProvider()
    )

    response = client.post(
        "/chat",
        headers=auth_headers,
        json={
            "conversation_id": conversation_id,
            "message": "Hello Adonis"
        }
    )

    assert response.status_code == 503

    history_response = client.get(
        f"/conversations/{conversation_id}",
        headers=auth_headers
    )

    assert history_response.json()["messages"] == []


def create_conversation(client, auth_headers):
    response = client.post(
        "/conversations",
        headers=auth_headers
    )

    assert response.status_code == 200
    return response.json()["conversation_id"]


def test_create_conversation(client, auth_headers):
    conversation_id = create_conversation(client, auth_headers)

    assert isinstance(conversation_id, str)
    assert len(conversation_id) > 0


def test_get_empty_conversation(client, auth_headers):
    conversation_id = create_conversation(client, auth_headers)

    response = client.get(
        f"/conversations/{conversation_id}",
        headers=auth_headers
    )

    assert response.status_code == 200
    assert response.json()["messages"] == []


def test_chat_stores_conversation_history(client, auth_headers):
    conversation_id = create_conversation(client, auth_headers)

    response = client.post(
        "/chat",
        headers=auth_headers,
        json={
            "conversation_id": conversation_id,
            "message": "Hello Adonis"
        }
    )

    assert response.status_code == 200
    assert response.json()["response"] == "Mock response: Hello Adonis"

    history_response = client.get(
        f"/conversations/{conversation_id}",
        headers=auth_headers
    )

    messages = history_response.json()["messages"]

    assert len(messages) == 2
    assert messages[0] == {
        "role": "user",
        "content": "Hello Adonis"
    }
    assert messages[1] == {
        "role": "assistant",
        "content": "Mock response: Hello Adonis"
    }


def test_conversations_are_isolated(client, auth_headers):
    first_id = create_conversation(client, auth_headers)
    second_id = create_conversation(client, auth_headers)

    client.post(
        "/chat",
        headers=auth_headers,
        json={
            "conversation_id": first_id,
            "message": "This belongs to conversation one"
        }
    )

    response = client.get(
        f"/conversations/{second_id}",
        headers=auth_headers
    )

    assert response.status_code == 200
    assert response.json()["messages"] == []


def test_delete_conversation(client, auth_headers):
    conversation_id = create_conversation(client, auth_headers)

    response = client.delete(
        f"/conversations/{conversation_id}",
        headers=auth_headers
    )

    assert response.status_code == 200

    history_response = client.get(
        f"/conversations/{conversation_id}",
        headers=auth_headers
    )

    assert history_response.status_code == 404


def test_nonexistent_conversation_returns_404(client, auth_headers):
    response = client.get(
        "/conversations/nonexistent-id",
        headers=auth_headers
    )

    assert response.status_code == 404

def test_delete_nonexistent_conversation_returns_404(client, auth_headers):
    response = client.delete(
        "/conversations/nonexistent-id",
        headers=auth_headers
    )

    assert response.status_code == 404


def test_chat_with_nonexistent_conversation_returns_404(client, auth_headers):
    response = client.post(
        "/chat",
        headers=auth_headers,
        json={
            "conversation_id": "nonexistent-id",
            "message": "Hello Adonis"
        }
    )

    assert response.status_code == 404


def test_chat_with_empty_message_returns_422(client, auth_headers):
    conversation_id = create_conversation(client, auth_headers)

    response = client.post(
        "/chat",
        headers=auth_headers,
        json={
            "conversation_id": conversation_id,
            "message": ""
        }
    )

    assert response.status_code == 422


def test_chat_with_missing_message_returns_422(client, auth_headers):
    conversation_id = create_conversation(client, auth_headers)

    response = client.post(
        "/chat",
        headers=auth_headers,
        json={
            "conversation_id": conversation_id
        }
    )

    assert response.status_code == 422
