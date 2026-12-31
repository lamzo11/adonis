# Adonis

**A private, local-first personal AI assistant.**

Adonis is an open-source personal AI assistant designed around privacy, modularity, offline capability and owner-controlled automation.

The goal is to build an assistant that can operate locally, understand personal information, manage conversations, use tools and eventually interact with the user's digital environment — while keeping the owner in control of its capabilities and data.

> **Project status: Early development**
>
> Adonis is actively being developed. Some components are functional, while others are still being designed or planned. This repository is not yet intended for production deployment.

## Core principles

- **Local-first:** Run intelligence and core services locally whenever possible.
- **Privacy by default:** Personal data should remain under the owner's control.
- **Offline capability:** Core functionality should not depend on an internet connection.
- **Modular architecture:** Components and AI providers should be replaceable.
- **Owner-controlled autonomy:** External tool actions require explicit owner approval.
- **Portability:** The system should be deployable across different computers and hardware.

## Current features

| Feature | Status |
|---|---|
| FastAPI backend | Implemented |
| Local LLM integration through Ollama | Implemented |
| Qwen3 4B model integration | Implemented |
| LLM provider abstraction | Implemented |
| Conversation creation and management | Implemented |
| In-memory conversation history | Implemented |
| API bearer-token authentication | Implemented and tested |
| Persistent conversation storage | Planned |
| Owner approval gateway for external tools | Planned |
| Long-term memory | Planned |
| Document understanding and retrieval | Planned |
| Voice interaction | Planned |
| Desktop dashboard | Planned |
| Smart-home integration | Planned |

## Architecture overview

Adonis is being developed as a modular application.

The initial architecture consists of:

- **Backend:** Python and FastAPI.
- **Intelligence:** An interchangeable LLM provider interface.
- **Local inference:** Ollama.
- **Initial model:** Qwen3 4B.
- **Conversation management:** In-memory conversation manager.
- **Authentication:** Bearer-token authentication for protected API endpoints.
- **Future persistence:** SQLite and additional storage components.

The architecture is designed to evolve without tying the entire application to one model provider, database or hardware platform.

See [Architecture Overview](docs/architecture/overview.md) for more details.

## Technology stack

| Component | Technology |
|---|---|
| Backend | Python |
| API framework | FastAPI |
| Data validation | Pydantic |
| HTTP client | HTTPX |
| AI inference | Ollama |
| Initial LLM | Qwen3 4B |
| Initial configuration | Pydantic Settings |
| Initial storage | In-memory Python structures |
| Version control | Git |

## Getting started

### Prerequisites

- Linux environment (Ubuntu 24.04 recommended for the current development setup).
- Python 3.12 or compatible version.
- Git.
- Ollama.
- Sufficient system memory and hardware resources for your selected LLM.

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/adonis.git
cd adonis
```

Replace `YOUR_USERNAME` with the GitHub account or organization hosting the repository.

### 2. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

Install the current backend dependencies:

```bash
pip install fastapi uvicorn httpx pydantic-settings
```

### 4. Install and configure Ollama

Install Ollama using its official installation instructions:

https://ollama.com/download

Download the initial model:

```bash
ollama pull qwen3:4b
```

Verify that Ollama is responding:

```bash
curl http://localhost:11434/api/tags
```

### 5. Configure environment variables

Create your local configuration file:

```bash
cp .env.example .env
```

Generate a secure API token:

```bash
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

Put the generated value in `.env`:

```env
ADONIS_APP_NAME=Adonis
ADONIS_ENV=development
ADONIS_OLLAMA_URL=http://127.0.0.1:11434
ADONIS_MODEL=qwen3:4b
ADONIS_API_TOKEN=your_generated_secret
```

Keep `.env` private. Never commit it to Git or share your API token.

### 6. Start the backend

```bash
python -m uvicorn backend.app.main:app --reload
```

The development API should be available at:

http://127.0.0.1:8000

### 7. Explore the API

Open the interactive API documentation:

http://127.0.0.1:8000/docs

Protected endpoints require a valid bearer token. Use the Swagger **Authorize** function to authenticate.

The health endpoint is publicly accessible:

```bash
curl http://127.0.0.1:8000/health
```

### 8. API testing Helper

Adonis includes a small shell script for making authenticated API requests during local development.

The `scripts/adonis-curl.sh` helper automatically loads `ADONIS_API_TOKEN` from the local `.env` file and adds it to outgoing requests.

**Usage:**

```bash
./scripts/adonis-curl.sh [curl options] URL
```

**Examples:**

Create a conversation:

```bash
./scripts/adonis-curl.sh -X POST http://127.0.0.1:8000/conversations
```

Retrieve a conversation:

```bash
./scripts/adonis-curl.sh http://127.0.0.1:8000/conversations/YOUR_CONVERSATION_ID
```

Send a message:

```bash
./scripts/adonis-curl.sh -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"conversation_id":"YOUR_CONVERSATION_ID","message":"Hello Adonis!"}'
```

**Requirements:**
- Adonis must be running locally.
- A valid `ADONIS_API_TOKEN` must be configured in `.env`.
- The `.env` file must remain excluded from version control.


## Security

Security is a fundamental design requirement for Adonis.

Current protections include:

- Local API binding during development.
- Bearer-token authentication for protected API endpoints.
- Environment-based secret configuration.
- Git exclusions for local environment files and generated data.

Further protections, including persistent data encryption, device authorization, a tool approval gateway and sandboxed execution, remain under development.

Read [SECURITY.md](SECURITY.md) before experimenting with Adonis.

## Project structure

```text
adonis/
├── backend/
│   └── app/
│       ├── api/
│       ├── core/
│       ├── intelligence/
│       │   └── providers/
│       ├── memory/
│       └── tools/
├── data/
│   ├── documents/
│   ├── memory/
│   └── models/
├── docs/
│   ├── api/
│   ├── architecture/
│   ├── decisions/
│   ├── development/
│   ├── getting-started/
│   └── security/
├── frontend/
├── infrastructure/
├── scripts/
├── services/
├── .env.example
├── .gitignore
├── README.md
└── SECURITY.md
```

## Roadmap

The project is being developed incrementally.

1. Establish the backend and local LLM integration.
2. Implement foundational security and authentication.
3. Introduce persistent storage.
4. Develop the security gateway and owner approval workflow.
5. Implement long-term memory and document retrieval.
6. Develop voice interaction.
7. Build the user interface.
8. Introduce controlled automation and integrations.
9. Improve portability and deployment options.

## Documentation

Technical documentation is maintained in the [`docs/`](docs/) directory.

- [Architecture](docs/architecture/overview.md)
- [Installation](docs/getting-started/installation.md)
- [Security Policy](SECURITY.md)

Documentation will evolve alongside implementation.

## Contributing

Adonis is currently in early development. Contribution guidelines and development documentation will be expanded as the architecture stabilizes.

Before proposing new integrations or capabilities, please consider the project's privacy and security principles.

## License

License not yet specified. All rights are currently reserved unless a license is added to this repository.
