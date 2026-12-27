# Adonis — Coding Guidelines

## 1. Purpose

This document defines the coding conventions and development practices used in Adonis.

The objective is to maintain a codebase that is readable, modular, testable, secure, and easy to extend.

These guidelines apply to current and future contributors.

## 2. General principles

All code should follow these principles:

- **Readability:** Code should be easy to understand.
- **Modularity:** Each component should have a clearly defined responsibility.
- **Maintainability:** Avoid unnecessary complexity and duplication.
- **Testability:** Components should be designed so they can be tested independently.
- **Security:** Validate inputs and enforce access controls at trusted application boundaries.
- **Portability:** Avoid unnecessary dependencies on a particular operating system or hardware configuration.

Prefer simple, explicit solutions over unnecessary abstractions.

## 3. Python conventions

Adonis currently uses Python for its backend.

Follow standard Python conventions and PEP 8 where practical.

### 3.1 Naming conventions

| Element | Convention | Example |
|---|---|---|
| Variables | `snake_case` | `conversation_id` |
| Functions | `snake_case` | `create_conversation()` |
| Classes | `PascalCase` | `ConversationManager` |
| Constants | `UPPER_SNAKE_CASE` | `DEFAULT_TIMEOUT` |
| Modules | `snake_case` | `conversation.py` |

Use descriptive names that communicate intent.

Avoid unexplained abbreviations.

### 3.2 Imports

Organize imports in the following order:

1. Python standard library.
2. Third-party dependencies.
3. Internal Adonis modules.

Separate each group with a blank line.

Example:

```python
import os
from functools import lru_cache

from pydantic_settings import BaseSettings

from backend.app.core.config import get_settings
```

Avoid wildcard imports.

### 3.3 Type hints

Use type hints for function parameters, return values, and important data structures.

Example:

```python
def get_history(conversation_id: str) -> list[dict[str, str]]:
    ...
```

Type hints improve readability, editor support, and static analysis.

### 3.4 Documentation

Use docstrings for public classes and functions when their purpose or behavior is not immediately obvious.

Example:

```python
class ConversationManager:
    """Manage conversation histories."""
```

Comments should explain why something is done, not simply repeat what the code already says.

## 4. Architecture and module organization

Each module should have a clearly defined responsibility.

Current architectural areas include:

- `core`: Shared configuration and foundational functionality.
- `intelligence`: Language model interfaces and providers.
- `memory`: Conversation and future memory management.
- `main.py`: Application entry point and current API endpoints.

### 4.1 Separation of concerns

Avoid placing unrelated functionality in the same module.

For example:
- HTTP request handling belongs in the API layer.
- Language model communication belongs in the intelligence layer.
- Conversation management belongs in the memory layer.
- Shared security mechanisms belong in the core layer.

As the application grows, extract business logic from API endpoints into dedicated services.

### 4.2 Interfaces and abstractions

Use clearly defined interfaces when multiple implementations may be needed.

For example, language model providers should follow the `LLMProvider` protocol.

Avoid creating abstractions without a concrete architectural purpose.

### 4.3 Dependency management

Prefer dependency injection over directly constructing complex dependencies throughout the application.

Avoid circular imports.

High-level application logic should not become tightly coupled to specific infrastructure implementations.

## 5. Asynchronous programming

The current backend uses asynchronous FastAPI endpoints and HTTPX for communication with Ollama.

Use `async` and `await` when working with asynchronous operations.

Example:

```python
async def chat(messages: list[dict[str, str]]) -> str:
    async with httpx.AsyncClient(timeout=120.0) as client:
        response = await client.post(...)
        response.raise_for_status()
        return response.json()["message"]["content"]
```

Avoid blocking operations inside asynchronous endpoints.

Use asynchronous libraries when appropriate, or explicitly isolate blocking operations.

## 6. Error handling

Handle expected failures explicitly.

Use appropriate exceptions and HTTP status codes at API boundaries.

Examples:
- `401`: Authentication failure.
- `404`: Requested resource not found.
- `422`: Request validation failure.
- `503`: Required service unavailable.

Avoid silently swallowing exceptions.

Do not expose credentials, private data, or unnecessary internal implementation details in error responses.

## 7. Configuration and secrets

Application configuration should be centralized.

Use environment variables and the settings module for environment-specific values.

Never hardcode:
- API tokens.
- Passwords.
- Private keys.
- External service credentials.

Never commit `.env` or other sensitive configuration files.

## 8. Security conventions

Security must be considered during implementation, not added as an afterthought.

Contributors should:

- Validate untrusted inputs.
- Apply least privilege.
- Enforce authorization on the backend.
- Treat language model output as untrusted.
- Treat documents and external content as untrusted data.
- Avoid unrestricted shell or filesystem access.
- Keep secrets out of logs and model prompts.
- Require explicit owner approval for external tool actions.

The language model must never be the authority responsible for granting permissions.

## 9. Testing expectations

New functionality should include appropriate tests.

Tests should cover:
- Expected behavior.
- Invalid inputs.
- Error conditions.
- Authentication and authorization boundaries.
- Component interactions where relevant.

Tests should not depend on real external services unless the test is explicitly an integration test.

Use mocks or controlled test dependencies when appropriate.

A formal automated testing structure is planned for the project.

## 10. Logging

Use structured, meaningful logs when logging functionality is introduced.

Logs should help diagnose failures without exposing:
- Authentication tokens.
- Passwords.
- Private documents.
- Sensitive conversation content.
- External service credentials.

Security-relevant actions should eventually be recorded through a dedicated audit mechanism.

## 11. Git conventions

Use descriptive commit messages.

Examples:

```text
feat: add persistent conversation storage
fix: handle unavailable Ollama service
docs: update API endpoint reference
refactor: extract conversation service
test: add authentication tests
```

Keep commits focused on a logical change.

Review staged changes before committing.

## 12. Documentation requirements

Documentation should be updated whenever changes affect:

- Architecture.
- Public API behavior.
- Configuration.
- Security controls.
- Installation or development procedures.

Code and documentation should describe the same actual behavior.

Do not document planned functionality as implemented.

## 13. Pull request expectations

Before proposing a change:

1. Verify that the application starts.
2. Run relevant tests.
3. Review the implementation for security issues.
4. Check formatting and typing.
5. Update affected documentation.
6. Review the final Git diff.

Changes should be focused, understandable, and consistent with the project's architectural principles.

## 14. Guiding principle

The objective is not to build the largest possible system.

The objective is to build a reliable, private, modular, and maintainable personal assistant whose capabilities
remain under the owner's control.
