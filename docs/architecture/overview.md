# Adonis — Architecture Overview

## 1. Introduction

Adonis is a local-first personal AI assistant designed to operate primarily on the owner's own hardware.

Its architecture prioritizes:

- **Privacy:** Personal data should remain under the owner's control.
- **Local operation:** Core functionality should work without an internet connection.
- **Modularity:** Components should be replaceable without requiring a complete redesign.
- **Security:** Access to protected resources and external actions must be controlled.
- **Portability:** Adonis should be deployable on different devices and hardware configurations.

This document describes the current architecture and its planned evolution.

## 2. Architecture principles

### 2.1 Local-first design

Adonis uses locally hosted services whenever possible. Its current language model runs through Ollama rather than relying on a cloud-based AI API.

### 2.2 Provider independence

The intelligence layer defines a common interface for language model providers. This is intended to make it possible to replace Ollama with another provider without coupling the rest of the application to a particular model.

Currently, the Ollama provider is the only implemented provider.

### 2.3 Separation of responsibilities

The application is organized into independent modules:

- **API layer:** Receives HTTP requests, validates input, and returns responses.
- **Services layer:** Coordinates application workflows and business logic.
- **Intelligence layer:** Communicates with language models through a common provider interface.
- **Memory layer:** Manages conversation history.
- **Core layer:** Contains shared configuration and security functionality.

### 2.4 Owner-controlled autonomy

Future integrations and external tools must operate under explicit owner authorization. No unrestricted execution of external actions is intended.

## 3. High-level architecture

The current application follows this request flow:

```mermaid
flowchart TD
    A[Client / Swagger UI] --> B[FastAPI Application]
    B --> C[API Router]
    C --> D{Authentication}
    D -->|Invalid token| E[401 Unauthorized]
    D -->|Valid token| F[Chat Route]
    F --> G[ChatService]

    G -->|Retrieve history| H[Conversation Manager]
    H --> G

    G -->|Generate response| I[LLM Provider Interface]
    I --> J[Ollama Provider]
    J --> K[Ollama Local API]
    K --> L[Qwen3 4B]

    L --> K
    K --> J
    J --> I
    I --> G

    G -->|Store messages| H
    G --> F
    F --> B
    B --> A
```
The API is organized into dedicated route modules for chat and conversation management. Request and response models are defined separately in the API schemas module.

The diagram represents the current chat flow. The health endpoint is publicly accessible and does not require authentication.

## 4. Main components

### 4.1 Backend API

**Technology:** Python, FastAPI

The backend is organized into the following modules:

- **Application entry point (`main.py`):** Creates the FastAPI application and registers routers.
- **API routes (`api/routes/`):** Handles chat and conversation HTTP requests.
- **API schemas (`api/schemas/`):** Defines request and response models.
- **Application services (`services/`):** Coordinates application workflows, including the chat process.
- **Dependency providers:** Supplies the required components to routes and services through FastAPI dependency injection.

The backend exposes HTTP endpoints for:

- Checking application health.
- Creating conversations.
- Retrieving conversation history.
- Sending messages.
- Deleting conversations.

Protected endpoints require a bearer token.

### 4.2 Application services

The services layer contains application-level logic and coordinates interactions between the API, memory, and intelligence components.

The current implementation includes:

- **ChatService:** Retrieves conversation history, prepares messages for the LLM provider, requests a response, and updates conversation history.

The service layer keeps application workflows separate from HTTP request handling.

Additional services may be introduced as the application grows.

### 4.3 Intelligence layer

**Technology:** Python, Ollama

The intelligence layer provides an abstraction for communicating with language models.

The current implementation uses:

- Ollama as the local inference server.
- Qwen3 4B as the language model.
- An asynchronous HTTP client to communicate with Ollama.

The provider interface is defined independently from its implementation.

### 4.4 Memory layer

The current memory component manages conversation histories in application memory.

It supports:

- Creating conversations.
- Retrieving conversation history.
- Adding messages.
- Deleting conversations.

**Current limitation:** Conversation history is stored in RAM. It is lost when the backend process stops or restarts.

Persistent storage is planned for a future development stage.

### 4.5 Core configuration and security

The core module currently contains:

- Environment-based application configuration.
- API bearer-token authentication.
- Shared application settings.

The current authentication mechanism uses a single shared API token. It does not yet provide individual device identities or device-specific permissions.

## 5. Current technology stack

| Component | Technology |
|---|---|
| Backend | Python |
| API framework | FastAPI |
| Language model runtime | Ollama |
| Current language model | Qwen3 4B |
| HTTP communication | HTTPX |
| Configuration | Pydantic Settings |
| Development environment | Ubuntu 24.04 / WSL2 |
| Version control | Git |

## 6. Current limitations

Adonis is still an early-stage development prototype.

The following capabilities are not yet implemented:

- Persistent conversation storage.
- Long-term personal memory.
- Document ingestion and retrieval.
- A dedicated frontend dashboard.
- Voice input and output.
- Device authorization and management.
- A security gateway for tool permissions.
- Explicit approval workflows for external actions.
- Sandboxed tool execution.
- Security audit logging.
- Encrypted persistent storage and backups.

These capabilities must be introduced incrementally without compromising the project's core principles.

## 7. Planned architectural evolution

The architecture is expected to evolve toward the following logical components:

1. **API layer:** Client communication and request handling.
2. **Identity and access layer:** Owner authentication and device authorization.
3. **Security gateway:** Validation, permission checks, and approval of external actions.
4. **Intelligence layer:** Language model providers and orchestration.
5. **Memory layer:** Conversation history and long-term memory.
6. **Knowledge layer:** Document ingestion, indexing, and retrieval.
7. **Tool integration layer:** Controlled interaction with external applications and services.
8. **Storage layer:** Local databases and encrypted backups.
9. **Interface layer:** Dashboard and voice interaction.

This is a target architecture, not a description of currently available functionality.

## 8. Architectural decisions

The following decisions guide the project's development:

- Local-first operation.
- Hybrid storage: local operational storage with encrypted external backups.
- Modular language model provider architecture.
- Owner-controlled access and external actions.
- Separation between application logic and infrastructure.

Detailed decisions will be documented in the `docs/decisions/` directory.
