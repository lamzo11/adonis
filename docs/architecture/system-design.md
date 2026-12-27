# Adonis — System Design

## 1. Purpose

This document describes the internal organization of Adonis, the responsibilities of its main components, and the rules governing communication between them.

The primary design objective is to maintain a modular, maintainable, and extensible system.

The architecture should allow individual components to evolve or be replaced without requiring major changes to unrelated parts of the application.

This document distinguishes between the current implementation and planned architectural components.

## 2. Design principles

### 2.1 Separation of concerns

Each module should have a clearly defined responsibility.

For example:
- The API handles incoming requests.
- The intelligence layer communicates with language models.
- The memory layer manages conversational context.
- The core layer provides shared configuration and security functionality.

A module should not take responsibility for tasks belonging to another module.

### 2.2 Loose coupling

Components should communicate through clearly defined interfaces rather than depending directly on implementation details.

For example, the application should depend on an LLM provider interface rather than requiring a specific model runtime throughout the codebase.

### 2.3 Dependency direction

High-level application logic should not become tightly coupled to infrastructure.

Whenever practical, infrastructure-specific implementations should depend on interfaces defined by the application.

### 2.4 Replaceability

Individual implementations should be replaceable.

Examples include:
- Replacing Ollama with another LLM provider.
- Replacing in-memory conversation storage with SQLite.
- Replacing or extending the API client interface with a dedicated dashboard.

### 2.5 Security boundaries

Security checks should be enforced by the backend, not trusted to the frontend.

Future tool integrations must pass through a dedicated authorization mechanism before performing external actions.

## 3. Current project structure

The backend currently follows this general organization:

```text
backend/
└── app/
    ├── core/
    │   ├── config.py
    │   └── security.py
    │
    ├── intelligence/
    │   ├── providers/
    │   │   └── ollama.py
    │   └── provider.py
    │
    ├── memory/
    │   └── conversation.py
    │
    └── main.py
```

The structure separates shared infrastructure, intelligence, memory management, and API entry points.

## 4. Component responsibilities

### 4.1 API layer

**Location:** `backend/app/main.py`

**Current implementation:** FastAPI.

Responsibilities:
- Define HTTP endpoints.
- Validate incoming request data.
- Apply authentication dependencies to protected endpoints.
- Coordinate application components.
- Return structured HTTP responses.
- Translate expected application errors into appropriate HTTP status codes.

The API layer should remain relatively thin.

Business logic should gradually move into dedicated services rather than accumulating inside endpoint functions.

### 4.2 Core layer

**Location:** `backend/app/core/`

Responsibilities:
- Centralize application configuration.
- Provide shared security mechanisms.
- Host foundational functionality used by other modules.

Current files:
- `config.py`: Loads application settings from environment variables.
- `security.py`: Validates bearer-token authentication.

Future responsibilities may include:
- Application lifecycle management.
- Logging configuration.
- Error handling.
- Authorization policies.
- Security gateway integration.

### 4.3 Intelligence layer

**Location:** `backend/app/intelligence/`

Responsibilities:
- Define the interface for language model providers.
- Manage communication with the selected provider.
- Return model responses to the application.

Current files:
- `provider.py`: Defines the `LLMProvider` protocol.
- `providers/ollama.py`: Implements communication with Ollama.

The interface is intended to prevent the rest of the application from depending directly on Ollama-specific functionality.

Only the Ollama implementation is currently connected to the application.

### 4.4 Memory layer

**Location:** `backend/app/memory/`

**Current implementation:** `ConversationManager`.

Responsibilities:
- Create conversation identifiers.
- Store conversation histories.
- Retrieve messages associated with a conversation.
- Append user and assistant messages.
- Delete conversations.

Current storage is in memory.

Planned evolution:
- Persistent conversation storage.
- Conversation metadata.
- Long-term memory.
- Memory retrieval and context selection.
- Data retention and deletion policies.

Conversation management and long-term personal memory should remain conceptually separate. A conversation transcript is not automatically a permanent personal memory.

## 5. Current component communication

The current chat request follows this sequence:

1. A client sends a request to the FastAPI backend.
2. FastAPI validates the request and checks authentication.
3. The endpoint retrieves the requested conversation history.
4. The endpoint adds the new user message to the context sent to the LLM.
5. The Ollama provider sends the request to the local Ollama API.
6. Ollama generates a response using the configured model.
7. The backend stores the user message and assistant response in the conversation history.
8. FastAPI returns the response to the client.

The conversation manager currently stores data in the backend process. No database is involved in this flow.

## 6. Dependency rules

The following rules should guide future development:

| Component | May depend on | Should avoid depending on |
|---|---|---|
| API | Application services, core security, request/response schemas | Database internals, provider-specific logic |
| Intelligence | Provider interfaces, provider implementations, HTTP clients | API endpoint implementation |
| Memory | Storage interfaces and storage implementations | HTTP request handling, LLM-specific code |
| Core | Shared configuration and foundational utilities | High-level application workflows |
| Tool integrations (planned) | Tool interfaces and security gateway | Unrestricted access to application resources |

These are intended architectural boundaries. The current codebase has not yet fully implemented all of them.

## 7. Planned application services

As the application grows, business logic should be extracted from `main.py` into dedicated services.

Potential services include:

- `ConversationService`: Coordinates conversation operations.
- `ChatService`: Coordinates conversation context and LLM interactions.
- `MemoryService`: Manages long-term memory operations.
- `DocumentService`: Handles document ingestion and retrieval.
- `ToolService`: Coordinates authorized tool execution.

These services are planned abstractions, not existing modules.

## 8. Future storage architecture

The selected storage strategy is hybrid.

### Local operational storage

The primary application data should be stored locally.

A future implementation may use SQLite for:
- Conversation histories.
- Conversation metadata.
- Memory records.
- Application settings where appropriate.

### External backups

Encrypted backups may be stored on an external destination.

Backup operations must:
- Be explicitly configured by the owner.
- Use encryption.
- Avoid exposing plaintext personal data to external storage providers.
- Support restoration and integrity checks.

External backups are not yet implemented.

## 9. Future security architecture

As Adonis gains capabilities, security should become a dedicated architectural concern.

The planned security gateway will be responsible for:
- Validating requested tool operations.
- Checking permissions.
- Presenting actions for owner approval.
- Ensuring approval applies only to the exact operation and arguments presented.
- Recording authorized and rejected actions.
- Preventing tools from bypassing application security policies.

The language model must never be treated as the authority responsible for granting its own permissions.

The security gateway and approval workflow are not yet implemented.

## 10. Evolution strategy

Adonis should evolve incrementally.

New components should be introduced when there is a concrete need, with clear interfaces and tests.

The recommended order is:

1. Stabilize the existing backend and configuration.
2. Introduce persistent conversation storage.
3. Extract application services from the API layer.
4. Improve authentication and device authorization.
5. Implement the security gateway and approval workflow.
6. Introduce long-term memory.
7. Add document understanding.
8. Develop the dashboard and voice interface.
9. Add controlled external integrations.

Each new capability should preserve the local-first and owner-controlled principles.

## 11. Design status

This document describes both implemented components and intended design constraints.

Implementation status should be updated as the codebase evolves. A planned interface or component
must not be considered available until it has been implemented and tested.
