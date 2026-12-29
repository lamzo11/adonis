# Adonis — Component Reference

## 1. Purpose

This document describes the main components of Adonis, their responsibilities, and their current implementation status.

It is intended to help developers understand the codebase and identify where new functionality should be introduced.

The document distinguishes between implemented components and planned components.

## 2. Backend application

**Location:** `backend/app/`

**Technology:** FastAPI

**Status:** Implemented

The backend application is organized into dedicated modules that separate
application initialization, HTTP routes, and request/response schemas.

### 2.1 Application entry point

**File:** `main.py`

The application entry point is responsible for:

- Creating the FastAPI application.
- Defining application metadata.
- Registering API routers.
- Exposing the public health endpoint.

It does not directly implement the chat or conversation endpoints.

### 2.2 API routes

**Location:** `api/routes/`

The route modules handle incoming HTTP requests.

| File | Responsibility |
|---|---|
| `chat.py` | Handles incoming chat requests and delegates the chat workflow to `ChatService` |
| `conversations.py` | Handles conversation creation, retrieval, and deletion |

Both routers apply bearer-token authentication to their endpoints.

### 2.3 API schemas

**Location:** `api/schemas/`

**File:** `chat.py`

Defines the Pydantic models used to validate chat requests and structure API responses.

Current models:

- `ChatRequest`
- `ChatResponse`
- `ConversationResponse`

### 2.4 Dependency providers

Dependencies are provided through dedicated modules:

| File | Responsibility |
|---|---|
| `intelligence/dependencies.py` | Provides the configured LLM provider |
| `memory/dependencies.py` | Provides the shared conversation manager |
| `services/dependencies.py` | Constructs `ChatService` with its required dependencies |

FastAPI dependency injection allows these components to be supplied to route handlers and replaced during testing.

### 2.5 Application services

**Location:** `services/`

**Status:** Partially implemented.

The services module contains application-level logic that coordinates operations across different components.

#### Chat service

**File:** `chat.py`

The `ChatService` coordinates the chat workflow.

Responsibilities:
- Retrieve the conversation history.
- Prepare the messages sent to the LLM provider.
- Request an assistant response.
- Store the user's message and the assistant's response in conversation history.

The service depends on the `LLMProvider` interface and the `ConversationManager`.

It does not handle HTTP requests, responses, or HTTP-specific error handling.

#### Service dependencies

**File:** `dependencies.py`

Provides the `ChatService` instance by injecting its required dependencies through FastAPI dependency injection.

### 2.6 Current endpoints

| Method | Endpoint | Purpose | Authentication |
|---|---|---|---|
| GET | `/health` | Check application availability | Not required |
| POST | `/conversations` | Create a conversation | Required |
| GET | `/conversations/{conversation_id}` | Retrieve conversation history | Required |
| DELETE | `/conversations/{conversation_id}` | Delete a conversation | Required |
| POST | `/chat` | Send a message | Required |

## 3. Core module

**Location:** `backend/app/core/`

**Status:** Implemented, with additional functionality planned.

The core module contains shared infrastructure used by the backend.

### 3.1 Configuration

**File:** `config.py`

**Technology:** Pydantic Settings

Responsibilities:
- Load application configuration.
- Read environment variables.
- Provide centralized settings.
- Avoid hardcoding sensitive configuration values.

Current configuration includes the application name, environment, Ollama URL, model name, and API token.

### 3.2 Authentication

**File:** `security.py`

**Technology:** FastAPI security utilities and Python's `secrets` module.

Responsibilities:
- Extract bearer-token credentials from requests.
- Validate the supplied token.
- Reject unauthenticated or incorrectly authenticated requests.

The current implementation uses a shared API token.

Device-specific authentication and authorization are planned.

## 4. Intelligence module

**Location:** `backend/app/intelligence/`

**Status:** Implemented.

The intelligence module provides the interface between Adonis and language models.

### 4.1 Provider interface

**File:** `provider.py`

Defines the `LLMProvider` protocol.

Current interface:

```python
class LLMProvider(Protocol):
    async def chat(self, messages: list[dict[str, str]]) -> str:
        ...
```

This interface establishes the expected behavior of a language model provider.

Any compatible implementation should accept a list of messages and return a text response asynchronously.

### 4.2 Ollama provider

**File:** `providers/ollama.py`

**Technology:** HTTPX and Ollama.

Responsibilities:
- Send chat requests to the local Ollama API.
- Specify the configured model.
- Forward conversation messages.
- Return the generated assistant response.
- Raise HTTP errors when the provider request fails.

Current model: Qwen3 4B.

### 4.3 Future providers

Additional providers may be implemented in the future.

Examples include:
- Other locally hosted models.
- Cloud-based providers, when explicitly enabled by the owner.
- Specialized models for particular tasks.

All providers should respect the common interface.

## 5. Memory module

**Location:** `backend/app/memory/`

**Status:** Implemented, with persistence planned.

### 5.1 Conversation manager

**File:** `conversation.py`

The `ConversationManager` is responsible for managing conversation histories.

Current operations:

| Method | Responsibility |
|---|---|
| `create_conversation()` | Creates a conversation and returns its ID |
| `get_history(conversation_id)` | Retrieves its message history |
| `add_message(conversation_id, role, content)` | Appends a message |
| `delete_conversation(conversation_id)` | Deletes the conversation |

### 5.2 Current storage behavior

Conversation histories are stored in a Python dictionary in memory.

Consequences:
- Conversations are available while the backend process is running.
- Data is not persisted to disk.
- Restarting the backend clears all conversations.
- Conversation storage is not yet suitable for long-term personal memory.

### 5.3 Planned memory components

Future memory functionality may include:

- Persistent conversation storage.
- Long-term memory.
- Memory retrieval.
- Context selection.
- Memory update and deletion policies.

Long-term memory should be designed separately from raw conversation history.

## 6. Planned components

The following components are part of the intended architecture but have not yet been implemented.

### 6.1 Security gateway

Will validate and authorize operations involving external tools.

It should enforce:
- Permission checks.
- Explicit owner approval.
- Exact operation and argument validation.
- Execution restrictions.
- Audit logging.

### 6.2 Knowledge and document processing

Will manage document ingestion, indexing, retrieval, and the use of relevant documents as context for the assistant.

### 6.3 Tool integration system

Will provide controlled access to external applications, services, and local capabilities.

Tools must not have unrestricted access to the system.

### 6.4 User interface

A future dashboard and voice interface will provide alternative ways to interact with Adonis.

These interfaces will communicate with the backend through defined APIs.

## 7. Component interaction rules

The following rules should be maintained:

1. API endpoints should not contain complex business logic.
2. Language model implementations should follow the provider interface.
3. Memory management should not depend on HTTP request handling.
4. Configuration should be centralized.
5. Security policies must be enforced by the backend.
6. External tools must go through an authorization mechanism.
7. Components should expose clear interfaces and be independently testable.

## 8. Implementation status summary

| Component | Status |
|---|---|
| FastAPI backend | Implemented |
| Core configuration | Implemented |
| Bearer-token authentication | Implemented |
| LLM provider interface | Implemented |
| Ollama provider | Implemented |
| Conversation manager | Implemented |
| Persistent storage | Planned |
| Application services | Partially implemented |
| Long-term memory | Planned |
| Security gateway | Planned |
| Document processing | Planned |
| Tool integrations | Planned |
| Dashboard | Planned |
| Voice interface | Planned |

## 9. Maintenance

This document should be updated whenever components are introduced, removed, renamed, or undergo significant
architectural changes.
Implementation status must reflect tested functionality rather than intended functionality.
