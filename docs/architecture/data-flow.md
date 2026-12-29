# Adonis — Data Flow

## 1. Purpose

This document describes how data moves through Adonis, from incoming user requests to generated responses and stored conversation history.

It covers the current implementation and identifies planned data flows for future capabilities.

## 2. Current chat request lifecycle

The current chat lifecycle consists of the following stages:

1. Request reception.
2. Authentication.
3. Request validation.
4. Chat service invocation.
5. Conversation retrieval.
6. Context preparation.
7. Language model inference.
8. Conversation history update.
9. Response delivery.

## 3. Current chat data flow

```mermaid
flowchart TD
    A[User / Client] --> B[FastAPI Application]
    B --> C[Chat Router]
    C --> D[Bearer Token Validation]
    D -->|Invalid| E[401 Unauthorized]
    D -->|Valid| F[Request Validation]
    F -->|Invalid| G[422 Validation Error]
    F -->|Valid| H[Chat Route Handler]

    H --> I[ChatService]
    I --> J[Retrieve Conversation History]
    J --> K[Conversation Manager]
    K -->|Not found| L[KeyError]
    L --> H
    H --> M[404 Not Found]
    K -->|Found| N[Prepare Message History]

    N --> O[LLM Provider Interface]
    O --> P[Ollama Provider]
    P --> Q[Ollama API]
    Q --> R[Qwen3 4B]

    R --> Q
    Q --> P
    P -->|Success| O
    O --> I

    P -->|HTTP Error| I
    I -->|Propagate exception| H
    H --> S[503 Service Unavailable]

    I --> T[Update Conversation History]
    T --> K
    K --> I

    I --> U[Return Assistant Response]
    U --> H
    H --> V[Return Chat Response]
    V --> A
```

## 4. Detailed processing stages

### 4.1 Request reception

The client sends an HTTP POST request to:

`POST /chat`

The request contains:

- A conversation identifier.
- The user's message.

Example:

```json
{
  "conversation_id": "example-conversation-id",
  "message": "Hello Adonis!"
}
```

### 4.2 Authentication

The backend checks the bearer token before executing the protected endpoint.

The token is compared against the configured API token.

Possible outcomes:

- Valid token: request processing continues.
- Missing token: request is rejected with HTTP 401.
- Invalid token: request is rejected with HTTP 401.

The token is not included in the conversation history or forwarded to the language model.

### 4.3 Request validation

FastAPI and Pydantic validate the request structure.

The message must:
- Be a string.
- Contain at least one character.
- Not exceed 10,000 characters.

Invalid requests are rejected before the chat endpoint processes them.

### 4.4 Conversation retrieval

The `ChatService` uses the supplied conversation identifier to retrieve the corresponding history from `ConversationManager`.

If the conversation does not exist, `ConversationManager` raises a `KeyError`. The chat route catches this exception and returns HTTP 404.

### 4.5 Context preparation

The `ChatService` combines the existing conversation history with the new user message.

The resulting message list is passed to the LLM provider through the `LLMProvider` interface.

The current implementation does not yet perform advanced context selection, summarization, or token-budget management.

### 4.6 Language model inference

The `ChatService` calls the LLM provider interface, which delegates the request to the configured provider implementation.

The current Ollama provider sends an asynchronous HTTP request to the local Ollama API.

The request includes:

- The configured model name.
- The conversation messages.
- The non-streaming response setting.

Ollama processes the request using the selected model, currently Qwen3 4B.

### 4.7 Conversation history update

After receiving a successful response from the LLM provider, the `ChatService` uses `ConversationManager` to append two messages to the conversation history:

1. The user's message.
2. The assistant's response.

This ensures that subsequent requests can use the previous exchange as context.

If the provider request fails, the backend returns HTTP 503 and does not append the new exchange to the conversation history.

### 4.8 Response delivery

The backend returns a structured response containing:

- The conversation identifier.
- The assistant's generated response.

The client can use the same conversation identifier for subsequent messages.

## 5. Conversation data structure

Conversation history is currently represented as a list of message dictionaries.

Example:

```python
[
    {
        "role": "user",
        "content": "Hello Adonis!"
    },
    {
        "role": "assistant",
        "content": "Hello! How can I help you?"
    }
]
```

Each message contains a role and its corresponding content.

The current implementation supports user and assistant messages.

## 6. Data storage and lifecycle

### 6.1 Current behavior

Conversation histories are stored in the backend process's memory.

This means:
- Data remains available during the lifetime of the process.
- No database is currently involved.
- Restarting the backend clears all conversation histories.
- Deleting a conversation removes it from the in-memory dictionary.

### 6.2 Planned persistent storage

A future storage layer will provide persistent conversation storage.

SQLite is a candidate for local operational storage.

The planned implementation should support:
- Saving conversations.
- Retrieving conversations after application restarts.
- Updating conversation metadata.
- Deleting conversations and their associated messages.

### 6.3 Long-term memory

Long-term memory will be a separate capability.

It may extract and retain selected information from interactions, subject to owner-controlled memory policies.

Conversation history should not automatically become permanent memory.

## 7. Error handling

The chat route maps exceptions raised during service execution to appropriate HTTP responses.
The current chat endpoint handles the following expected errors:

| Situation | HTTP status | Behavior |
|---|---|---|
| Missing authentication token | 401 | Reject request |
| Invalid authentication token | 401 | Reject request |
| Invalid request data | 422 | Reject request |
| Unknown conversation ID | 404 | Return not found |
| LLM provider HTTP failure | 503 | Report provider unavailable |

Unexpected internal errors are not yet covered by a comprehensive centralized error-handling system.

## 8. Privacy and data handling

The current architecture sends conversation messages to the locally hosted Ollama API.

The API token is used for authentication and is not part of the model input.

Current limitations:
- Conversation data is not encrypted at rest because it is stored only in process memory.
- There is no persistent backup mechanism.
- There is no centralized data-retention policy.
- There is no document or external-service data flow yet.

Future integrations must respect the project's local-first principles and require explicit authorization where external actions or services are involved.

## 9. Future data flows

As Adonis evolves, additional data flows will be introduced.

### 9.1 Document processing

A future document workflow may involve:

1. Owner submits a document.
2. Backend validates the file.
3. Document processing extracts its content.
4. Content is indexed locally.
5. Relevant passages are retrieved when needed.
6. Selected context is provided to the language model.

### 9.2 Tool execution

A future tool workflow must involve:

1. The assistant proposes an action.
2. The backend validates the requested operation.
3. The security gateway checks permissions.
4. The owner explicitly approves the exact operation and arguments.
5. The authorized tool executes the action.
6. The result is validated and returned to the assistant.
7. The action and its outcome are recorded in an audit log.

The language model must not execute external actions directly.

### 9.3 Backup and restoration

A future backup workflow will:
- Select eligible local data.
- Encrypt it before external storage.
- Verify backup integrity.
- Allow controlled restoration.

Backup destinations and operations must be configured by the owner.

## 10. Design constraints

All future data flows should respect the following requirements:

- Minimize unnecessary data movement.
- Keep personal data local by default.
- Never expose authentication secrets to language models.
- Validate incoming data before processing.
- Treat external content as untrusted input.
- Enforce authorization on the backend.
- Make data deletion and retention explicit.
- Encrypt sensitive persistent data and external backups.

## 11. Maintenance

Update this document whenever a significant data flow changes or a new subsystem is introduced.

Document actual behavior separately from planned functionality.
