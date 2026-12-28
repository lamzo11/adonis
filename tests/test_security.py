def test_health_endpoint_is_public(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "online"


def test_missing_token_returns_401(client):
    response = client.post("/conversations")

    assert response.status_code == 401


def test_invalid_token_returns_401(client):
    response = client.post(
        "/conversations",
        headers={"Authorization": "Bearer wrong-token"}
    )

    assert response.status_code == 401


def test_valid_token_allows_access(client):
    response = client.post(
        "/conversations",
        headers={"Authorization": "Bearer test-secret-token"}
    )

    assert response.status_code == 200
    assert "conversation_id" in response.json()
