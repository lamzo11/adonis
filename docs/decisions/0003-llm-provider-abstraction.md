# ADR 0003: LLM Provider Abstraction

- **Status:** Accepted
- **Date:** 2026-12-27
- **Decision owners:** Adonis project owner

## 1. Context

Adonis relies on a language model to interpret user requests and generate responses.

Different language models and inference platforms offer different capabilities, performance characteristics,
hardware requirements, and deployment models.

Examples include:

- Ollama with locally hosted models.
- Other local inference runtimes.
- Cloud-based language model APIs.
- Specialized models designed for particular tasks.

Tightly coupling the application to one provider would make future changes difficult and could limit portability.

Adonis therefore needs a way to communicate with different language model providers through a common interface.

## 2. Decision

Adonis will use an **LLM provider abstraction**.

The application should interact with language models through a common interface rather than depending directly
on a specific provider implementation.

Each provider implementation will be responsible for translating the application's requests into the format required
by its underlying inference platform.

The rest of the application should depend on the interface, not on provider-specific implementation details.

## 3. Proposed architecture

The intended architecture is:

```mermaid
flowchart TD
    A[Application Services] --> B[LLM Provider Interface]
    B --> C[Provider Selection]
    C --> D[Ollama Provider]
    C --> E[Other Local Provider]
    C --> F[Cloud Provider]
    D --> G[Ollama Runtime]
    E --> H[Local Inference Runtime]
    F --> I[External API]
```

The application communicates with the selected provider through the common interface.

Provider selection and configuration should be handled independently from application business logic.

Cloud providers, if introduced, must remain optional and subject to explicit owner authorization.

## 4. Current implementation

The project currently defines an `LLMProvider` protocol.

**Location:** `backend/app/intelligence/provider.py`

Current interface:

```python
from typing import Protocol

class LLMProvider(Protocol):
    async def chat(self, messages: list[dict[str, str]]) -> str:
        ...
```

This protocol defines a common asynchronous chat operation.

The current Ollama implementation is located at:

`backend/app/intelligence/providers/ollama.py`

It communicates with the local Ollama API using HTTPX.

The application currently uses Qwen3 4B through Ollama.

The provider interface exists, but provider selection and dependency injection have not yet been fully implemented.
The application currently instantiates `OllamaProvider` directly.

## 5. Design requirements

Future provider implementations should:

- Follow the common provider interface.
- Accept a consistent message representation.
- Return a consistent response structure.
- Handle provider-specific errors appropriately.
- Support asynchronous execution where applicable.
- Avoid exposing provider-specific details to unrelated application modules.
- Respect application security and privacy policies.

Provider implementations should also document their specific capabilities and limitations.

## 6. Alternatives considered

### 6.1 Direct integration with Ollama

Under this approach, application components would communicate directly with the Ollama API.

**Advantages:**
- Simple initial implementation.
- Fewer abstraction layers.
- Direct access to Ollama-specific functionality.

**Disadvantages:**
- Strong dependency on Ollama.
- More difficult provider replacement.
- Provider-specific logic spreads across the application.
- Reduced portability.

**Decision:** Rejected as the long-term architecture.

Ollama remains the initial implementation.

### 6.2 Common provider interface

Under this approach, the application communicates through a shared interface implemented by individual providers.

**Advantages:**
- Easier provider replacement.
- Reduced coupling.
- Better testability.
- More flexible deployment options.
- Easier mocking during automated tests.

**Disadvantages:**
- Additional abstraction and maintenance.
- Provider-specific capabilities may not map perfectly to a common interface.
- Advanced features may require optional capability extensions.

**Decision:** Accepted.

## 7. Error handling

Provider failures should be handled consistently at the application boundary.

Potential failure categories include:

- Provider unavailable.
- Connection timeout.
- Authentication failure.
- Model unavailable.
- Invalid provider response.
- Request rejected by the provider.

The application should distinguish expected provider failures from unexpected internal errors.

Provider-specific exceptions should not leak unnecessarily into unrelated application modules.

## 8. Configuration and provider selection

Provider configuration should eventually be centralized.

Potential configuration values include:

- Provider identifier.
- Provider endpoint.
- Model identifier.
- Connection timeout.
- Optional authentication credentials.
- Provider-specific capabilities.

The application should be able to select a provider without requiring changes to unrelated business logic.

Sensitive credentials must remain outside source code and must never be included in model prompts.

## 9. Testing strategy

The abstraction makes it possible to test application logic without requiring a real language model.

Future tests should include:

- Testing the provider interface.
- Testing the Ollama implementation independently.
- Mocking providers in application tests.
- Testing provider failures and timeouts.
- Testing provider selection.
- Verifying that all implementations respect the expected contract.

## 10. Security and privacy considerations

Provider independence must not weaken Adonis's privacy requirements.

Local providers should remain the default.

If an external provider is enabled:

- The owner must explicitly authorize its use.
- The application must identify what data will be transmitted.
- Sensitive information must not be transmitted without the required authorization.
- External credentials must be stored securely.
- Provider responses must be treated as untrusted data.

The language model provider must never control the application's authorization policies.

## 11. Consequences

### Positive consequences

- Reduced dependency on a single inference platform.
- Easier integration of alternative models.
- Improved testability.
- Better portability across hardware and environments.
- Greater flexibility in balancing performance, privacy, and capabilities.

### Negative consequences

- Additional abstraction complexity.
- Potential limitations in representing provider-specific features.
- Additional testing and maintenance responsibilities.

## 12. Implementation status

Implemented:
- `LLMProvider` protocol.
- Ollama provider implementation.
- Asynchronous communication with Ollama.
- Basic provider-independent message interface.

Not yet implemented:
- Provider registry.
- Dynamic provider selection.
- Dependency injection.
- Additional provider implementations.
- Standardized provider error hierarchy.
- Advanced capability negotiation.

The current application still directly instantiates `OllamaProvider`.

## 13. Future considerations

Future development may introduce:

- Provider registry and factory.
- Dependency injection.
- Multiple local inference runtimes.
- Optional cloud providers.
- Model capability descriptions.
- Streaming responses.
- Structured outputs.
- Embedding model interfaces.
- Task-specific model routing.

New interfaces should be introduced when justified by actual requirements rather than creating unnecessary
abstraction layers.

## 14. References

- `README.md`
- `docs/architecture/overview.md`
- `docs/architecture/system-design.md`
- `docs/architecture/components.md`
- `docs/architecture/data-flow.md`
- `backend/app/intelligence/provider.py`
- `backend/app/intelligence/providers/ollama.py`
