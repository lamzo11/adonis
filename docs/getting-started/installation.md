# Adonis — Installation Guide

## 1. Introduction

This guide explains how to install and run Adonis in a local development environment.

The current installation procedure targets Ubuntu 24.04 LTS, including Ubuntu running under WSL2 on Windows.

Adonis is currently an early-stage development project. Installation instructions may evolve as the architecture develops.

## 2. Prerequisites

Before installing Adonis, ensure the following software is available.

| Software | Recommended version | Purpose |
|---|---|---|
| Ubuntu | 24.04 LTS | Development environment |
| Python | 3.12 or later | Backend runtime |
| Git | 2.x or later | Version control |
| Ollama | Compatible current release | Local LLM runtime |

Hardware recommendations depend on the language model being used.

A GPU is optional, but compatible GPU acceleration can improve inference performance.

## 3. Clone the repository

Clone the Adonis repository:

```bash
git clone https://github.com/YOUR_USERNAME/adonis.git
cd adonis
```

Replace `YOUR_USERNAME` with the GitHub account or organization hosting the repository.

## 4. Install Ollama

Ollama provides the local inference runtime used by Adonis.

Install Ollama using its official installation instructions:

https://ollama.com/download

Verify the installation:

```bash
ollama --version
```

Download the current Adonis model:

```bash
ollama pull qwen3:4b
```

Verify that the model is available:

```bash
ollama list
```

Test the model:

```bash
ollama run qwen3:4b
```

If the model responds successfully, Ollama is ready.

Exit the interactive session when finished.

## 5. Configure Python

Check the installed Python version:

```bash
python3 --version
```

Create a virtual environment from the repository root:

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

The terminal prompt should now display `(.venv)`.

Upgrade pip:

```bash
python -m pip install --upgrade pip
```

Install the current backend dependencies:

```bash
pip install fastapi uvicorn httpx pydantic-settings
```

Note: A dependency lockfile or requirements file will be introduced as the project matures.

## 6. Configure environment variables

Adonis uses environment variables for application configuration and authentication.

Create a local environment file:

```bash
cp .env.example .env
```

Generate a secure API token:

```bash
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

Copy the generated value into `.env`.

The configuration should follow this structure:

```env
# Application
ADONIS_APP_NAME=Adonis
ADONIS_ENV=development

# Ollama
ADONIS_OLLAMA_URL=http://127.0.0.1:11434
ADONIS_MODEL=qwen3:4b

# Authentication
ADONIS_API_TOKEN=your_generated_secret
```

Replace `your_generated_secret` with the generated token.

**Important:**
- Never commit `.env` to Git.
- Never share your API token publicly.
- Keep `.env.example` as a template without real secrets.

## 7. Start the backend

Ensure that:
- The virtual environment is activated.
- Ollama is running.
- The selected model is available.

From the repository root, start FastAPI:

```bash
python -m uvicorn backend.app.main:app --reload
```

By default, the development server listens on:

`http://127.0.0.1:8000`

Keep the server bound to localhost during development.

## 8. Verify the installation

### 8.1 Health check

Open the following address:

http://127.0.0.1:8000/health

Expected response:

```json
{
  "status": "online",
  "assistant": "Adonis"
}
```

### 8.2 API documentation

Open:

http://127.0.0.1:8000/docs

The Swagger interface provides access to the available API endpoints.

Protected endpoints require bearer-token authentication.

Use the `Authorize` button and enter:

`Bearer YOUR_API_TOKEN`

Replace `YOUR_API_TOKEN` with the value configured in `.env`.

### 8.3 Test a conversation

A basic verification workflow is:

1. Create a conversation.
2. Copy the returned conversation ID.
3. Send a message using that ID.
4. Retrieve the conversation history.
5. Confirm that the user and assistant messages are present.

## 9. Stopping Adonis

Stop the backend development server with:

```bash
Ctrl + C
```

To deactivate the Python virtual environment:

```bash
deactivate
```

Ollama may continue running independently.

## 10. Security considerations

The current installation is intended for local development.

- Do not expose the backend to the public internet.
- Do not expose the Ollama API to untrusted networks.
- Keep authentication secrets private.
- Do not commit `.env`.
- Review `SECURITY.md` before deploying or modifying access settings.

## 11. Troubleshooting

### Python virtual environment is not activated

Activate it again:

```bash
source .venv/bin/activate
```

### Missing Python package

Ensure the virtual environment is active, then install the required package.

### Ollama connection error

Check that Ollama is running:

```bash
ollama list
```

Check the local API:

```bash
curl http://127.0.0.1:11434/api/tags
```

### Model not found

Download the configured model:

```bash
ollama pull qwen3:4b
```

### API authentication error

Verify that:
- `.env` exists.
- `ADONIS_API_TOKEN` is configured.
- The token supplied through Swagger matches the configured token.

Do not share the token when requesting troubleshooting assistance.

## 12. Next steps

After successfully installing Adonis:

- Read `configuration.md` to understand application settings.
- Read `docs/architecture/overview.md` to understand the architecture.
- Consult `SECURITY.md` for security principles and limitations.
