# ADR 0001: Local-First Architecture

- **Status:** Accepted
- **Date:** 2026-12-27
- **Decision owners:** Adonis project owner

## 1. Context

Adonis is intended to be a private personal AI assistant operating primarily on hardware controlled by its owner.

Many AI assistant solutions rely heavily on cloud infrastructure for language model inference, data storage,
and application processing.

Although cloud services can provide scalability and convenience, they introduce additional considerations:

- Personal data must be transmitted to external infrastructure.
- Core functionality may depend on internet availability.
- External providers may impose usage limits or costs.
- The owner has less direct control over data processing and storage.
- Changes in provider availability or pricing may affect the application.

Adonis therefore requires an architecture that prioritizes local operation, privacy, and owner control.

## 2. Decision

Adonis will follow a **local-first architecture**.

Core application functionality should operate locally whenever technically feasible.

Local services should be preferred for:

- Language model inference.
- Conversation management.
- Personal memory.
- Document processing.
- Operational data storage.
- Core application logic.

Internet connectivity may be used for optional capabilities, but it must not become a mandatory dependency
for the assistant's core functionality.

External services must remain disabled by default and require explicit owner authorization when their use involves
external actions or data sharing.

## 3. Architectural implications

### 3.1 Local inference

Adonis will support locally hosted language models through a provider abstraction.

The current implementation uses Ollama with Qwen3 4B.

The provider abstraction is intended to allow alternative inference implementations without tightly coupling
application logic to a specific runtime.

### 3.2 Local storage

Operational data should be stored locally.

The selected storage strategy is hybrid:

- Local storage for normal application operations.
- Encrypted external backups for additional resilience.

### 3.3 Offline operation

Core functionality should remain available without an internet connection, provided its local dependencies
are available.

Optional online capabilities may become unavailable when disconnected without preventing the core assistant
from operating.

### 3.4 External integrations

External integrations must be optional.

Adonis must not silently send personal information to external services.

Any external action must pass through the application's security and owner-approval mechanisms.

### 3.5 Portability

The architecture should avoid unnecessary dependencies on a specific computer, operating system, GPU, or language model.

The application should be deployable on different compatible environments.

## 4. Alternatives considered

### 4.1 Cloud-first architecture

Under this approach, the application would rely primarily on cloud-hosted AI services and infrastructure.

**Advantages:**
- Easier access to powerful hosted models.
- Reduced local hardware requirements.
- Managed infrastructure.

**Disadvantages:**
- Greater dependency on internet connectivity.
- Increased external data exposure.
- Potential recurring costs.
- Reduced control over infrastructure and data processing.

**Decision:** Rejected as the primary architecture.

Cloud services may still be supported as optional providers in the future.

### 4.2 Fully local architecture

Under this approach, all application functionality, storage, inference, and integrations would remain exclusively
on local hardware.

**Advantages:**
- Maximum control over local data.
- Reduced dependence on external services.
- Strong offline capabilities.

**Disadvantages:**
- Hardware limitations.
- More demanding maintenance and backup responsibilities.
- Reduced access to certain external capabilities.

**Decision:** Not selected as an absolute restriction.

Adonis will remain local-first while allowing carefully controlled optional external integrations.

### 4.3 Hybrid local-first architecture

Under this approach, core functionality runs locally while optional external services can be used when
explicitly authorized.

**Advantages:**
- Local privacy and offline operation.
- Flexibility to integrate external capabilities.
- Owner control over data movement.
- Ability to adapt to different hardware configurations.

**Disadvantages:**
- More complex security and permission management.
- Additional configuration requirements.
- Greater responsibility for controlling external data flows.

**Decision:** Accepted.

## 5. Consequences

### Positive consequences

- Greater control over personal data.
- Reduced dependency on cloud providers.
- Better support for offline operation.
- More flexibility in selecting hardware and inference providers.
- Alignment with the project's privacy and ownership principles.

### Negative consequences

- Local hardware limits model size and inference performance.
- The owner is responsible for local maintenance.
- Backup and recovery mechanisms require additional engineering.
- Optional external integrations introduce security complexity.

## 6. Implementation status

The current implementation partially reflects this decision.

Implemented:
- FastAPI backend running locally.
- Ollama-based local inference.
- Local conversation management.
- Environment-based configuration.
- Language model provider interface.

Not yet implemented:
- Persistent local database.
- Encrypted external backups.
- Complete offline capability testing.
- Long-term memory.
- Controlled external integration framework.

The architecture is local-first by design, but complete offline resilience has not yet been demonstrated.

## 7. Future considerations

Future development must preserve the local-first principle.

Any proposal introducing a mandatory cloud dependency should require an explicit architectural review.

External services should remain optional, transparent, and subject to owner control.

## 8. References

- `README.md`
- `SECURITY.md`
- `docs/architecture/overview.md`
- `docs/architecture/system-design.md`
