# Changelog

All notable changes to Adonis will be documented in this file.

The project is currently in early development. Changes are recorded under `Unreleased` until an official release is published.

## [Unreleased]

### Added
- Initial FastAPI backend.
- Local LLM integration through Ollama.
- Qwen3 4B as the initial language model.
- LLM provider abstraction through a common interface.
- In-memory conversation management.
- Conversation creation, retrieval, deletion and chat endpoints.
- Bearer-token authentication for protected API endpoints.
- Environment-based application configuration.
- Initial security documentation and threat model.
- Architecture, API, development and getting-started documentation.
- Architecture Decision Records (ADRs) documenting key design choices.

### Security
- Added bearer-token verification for protected API endpoints.
- Added Git exclusions for local environment files and sensitive configuration.

### Documentation
- Added project README and security policy.
- Documented the current architecture, data flow and components.
- Documented installation, configuration and troubleshooting.
- Added development guidelines and testing strategy.
- Documented planned security controls and architectural improvements.
