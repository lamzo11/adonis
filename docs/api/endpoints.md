# Adonis — API Reference

## 1. Introduction

This document describes the HTTP API currently exposed by the Adonis backend.

The API is implemented using FastAPI and communicates with the application's internal components.

The current API supports:
- Health checks.
- Conversation creation.
- Conversation history retrieval.
- Conversation deletion.
- Sending messages to the assistant.

## 2. API implementation structure

The HTTP API is implemented using FastAPI and organized into dedicated modules:

| Location | Responsibility |
|---|---|
| `backend/app/main.py` | Creates the application and registers API routers |
| `backend/app/api/routes/chat.py` | Handles chat HTTP requests and delegates processing to `ChatService` |
| `backend/app/api/routes/conversations.py` | Handles conversation operations |
| `backend/app/api/schemas/chat.py` | Defines request and response models |
| `backend/app/services/chat.py` | Coordinates the chat workflow |
| `backend/app/services/dependencies.py` | Provides `ChatService` and injects its dependencies |
| `backend/app/intelligence/dependencies.py` | Provides the configured LLM provider |
| `backend/app/memory/dependencies.py` | Provides the shared conversation manager |
| `backend/app/core/security.py` | Handles bearer-token authentication |

FastAPI dependency injection supplies the required components to route handlers and application services.

The chat route receives a `ChatService` instance, which coordinates the conversation manager and LLM provider.

The API behavior and endpoint definitions described below reflect the current implementation.

## 3. Base URL

During local development, the API is available at:

```text
http://127.0.0.1:8000
```

The backend is intended to remain accessible through localhost during the current development stage.

## 4. Authentication

All endpoints except `GET /health` require bearer-token authentication.

### Authentication header

Include the following HTTP header in protected requests:

```http
Authorization: Bearer YOUR_API_TOKEN
```

Replace `YOUR_API_TOKEN` with the value configured through `ADONIS_API_TOKEN` in `.env`.

### Authentication behavior

| Situation | HTTP status |
|---|---|
| Valid token | Request proceeds |
| Missing token | 401 Unauthorized |
| Invalid token | 401 Unauthorized |

The API currently uses a single shared bearer token. Individual user accounts and device-specific authentication
are not yet implemented.

## 5. Endpoint reference

### 5.1 Health check

**Method:** `GET`

**Endpoint:** `/health`

**Authentication:** Not required.

**Description:**

Checks whether the Adonis backend is responding.

**Example request:**

```http
GET /health HTTP/1.1
Host: 127.0.0.1:8000
```

**Example response:**

```json
{
  "status": "online",
  "assistant": "Adonis"
}
```

**Success status:** `200 OK`

### 5.2 Create a conversation

**Method:** `POST`

**Endpoint:** `/conversations`

**Authentication:** Required.

**Description:**

Creates a new conversation and returns its unique identifier.

The identifier must be supplied when retrieving history or sending messages.

**Example request:**

```http
POST /conversations HTTP/1.1
Host: 127.0.0.1:8000
Authorization: Bearer YOUR_API_TOKEN
```

**Example response:**

```json
{
  "conversation_id": "example-conversation-id"
}
```

**Success status:** `200 OK`

### 5.3 Retrieve conversation history

**Method:** `GET`

**Endpoint:** `/conversations/{conversation_id}`

**Authentication:** Required.

**Description:**

Retrieves the messages associated with a conversation.

**Path parameter:**

| Parameter | Type | Required | Description |
|---|---|---|---|
| `conversation_id` | String | Yes | Identifier of the conversation |

**Example request:**

```http
GET /conversations/example-conversation-id HTTP/1.1
Host: 127.0.0.1:8000
Authorization: Bearer YOUR_API_TOKEN
```

**Example response:**

```json
{
  "conversation_id": "example-conversation-id",
  "messages": [
    {
      "role": "user",
      "content": "Hello Adonis!"
    },
    {
      "role": "assistant",
      "content": "Hello! How can I help you?"
    }
  ]
}
```

**Success status:** `200 OK`

**Possible errors:**

| HTTP status | Description |
|---|---|
| 401 | Authentication required or invalid token |
| 404 | Conversation not found |

### 5.4 Delete a conversation

**Method:** `DELETE`

**Endpoint:** `/conversations/{conversation_id}`

**Authentication:** Required.

**Description:**

Deletes the specified conversation and its in-memory message history.

**Path parameter:**

| Parameter | Type | Required | Description |
|---|---|---|---|
| `conversation_id` | String | Yes | Identifier of the conversation |

**Example request:**

```http
DELETE /conversations/example-conversation-id HTTP/1.1
Host: 127.0.0.1:8000
Authorization: Bearer YOUR_API_TOKEN
```

**Example response:**

```json
{
  "message": "Conversation deleted",
  "conversation_id": "example-conversation-id"
}
```

**Success status:** `200 OK`

**Possible errors:**

| HTTP status | Description |
|---|---|
| 401 | Authentication required or invalid token |
| 404 | Conversation not found |

### 5.5 Send a chat message

**Method:** `POST`

**Endpoint:** `/chat`

**Authentication:** Required.

**Description:**

Sends a message to Adonis within an existing conversation.

The chat route delegates the processing workflow to `ChatService`.

The service retrieves the conversation history, combines it with the new user message, and sends the resulting context to the configured language model provider.

After a successful response, the service appends both the user message and assistant response to the conversation history.

**Request body:**

| Field | Type | Required | Constraints |
|---|---|---|---|
| `conversation_id` | String | Yes | Must identify an existing conversation |
| `message` | String | Yes | Minimum 1 character, maximum 10,000 characters |

**Example request:**

```http
POST /chat HTTP/1.1
Host: 127.0.0.1:8000
Authorization: Bearer YOUR_API_TOKEN
Content-Type: application/json
```

```json
{
  "conversation_id": "example-conversation-id",
  "message": "Hello Adonis!"
}
```

**Example response:**

```json
{
  "conversation_id": "example-conversation-id",
  "response": "Hello! How can I help you?"
}
```

**Success status:** `200 OK`

**Possible errors:**

| HTTP status | Description |
|---|---|
| 401 | Authentication required or invalid token |
| 404 | Conversation not found |
| 422 | Invalid request data |
| 503 | Language model provider unavailable |

## 6. Complete conversation workflow

A typical interaction with Adonis follows this sequence.

### Step 1 — Check backend availability

```http
GET /health
```

### Step 2 — Create a conversation

```http
POST /conversations
Authorization: Bearer YOUR_API_TOKEN
```

Store the returned `conversation_id`.

### Step 3 — Send the first message

```http
POST /chat
Authorization: Bearer YOUR_API_TOKEN
Content-Type: application/json
```

```json
{
  "conversation_id": "example-conversation-id",
  "message": "My name is Alex."
}
```

### Step 4 — Continue the conversation

Use the same conversation identifier:

```json
{
  "conversation_id": "example-conversation-id",
  "message": "What is my name?"
}
```

The backend includes the existing conversation history when preparing the model request.

### Step 5 — Retrieve conversation history

```http
GET /conversations/example-conversation-id
Authorization: Bearer YOUR_API_TOKEN
```

### Step 6 — Delete the conversation

```http
DELETE /conversations/example-conversation-id
Authorization: Bearer YOUR_API_TOKEN
```

## 7. HTTP status codes

The following status codes are currently relevant to the API.

| Status | Meaning |
|---|---|
| 200 | Request completed successfully |
| 401 | Authentication failed |
| 404 | Requested conversation not found |
| 422 | Request validation failed |
| 503 | Language model provider unavailable |

## 8. Request validation

The `/chat` endpoint uses Pydantic request validation.

The `message` field must contain at least one character and cannot exceed 10,000 characters.

Invalid requests are rejected by FastAPI before the endpoint executes.

The current API does not define a custom error response schema for validation errors.

## 9. API limitations

The current API is an early development interface.

Known limitations include:

- Authentication uses a single shared token.
- Conversation data is stored in RAM.
- Conversation identifiers are generated by the backend.
- There is no pagination for conversation history.
- There is no streaming response support.
- There is no dedicated frontend API client yet.
- There is no device-specific access control.
- There is no rate-limiting mechanism.

## 10. Future API improvements

Potential future additions include:

- Conversation listing and metadata endpoints.
- Persistent conversation storage.
- Streaming chat responses.
- Authentication and device-management endpoints.
- Memory management endpoints.
- Document ingestion and retrieval endpoints.
- Tool authorization and approval endpoints.
- API versioning.

These endpoints must be documented when implemented.

## 11. Interactive API documentation

FastAPI automatically generates interactive API documentation.

During local development, it is available at:

```text
http://127.0.0.1:8000/docs
```

The OpenAPI schema is available at:

```text
http://127.0.0.1:8000/openapi.json
```

The Swagger interface can be used to test the current endpoints.
