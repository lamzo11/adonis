# Adonis — Configuration Guide

## 1. Introduction

Adonis uses environment variables to configure its runtime behavior.

Configuration values are loaded centrally through the settings module, allowing the application to be configured
without modifying its source code.

The current configuration system uses Pydantic Settings.

## 2. Configuration files

### 2.1 `.env`

The `.env` file contains local configuration values.

It is located at the root of the repository.

Example:

```env
ADONIS_APP_NAME=Adonis
ADONIS_ENV=development

ADONIS_OLLAMA_URL=http://127.0.0.1:11434
ADONIS_MODEL=qwen3:4b

ADONIS_API_TOKEN=your_generated_secret
```

This file must remain private and must never be committed to version control.

### 2.2 `.env.example`

The `.env.example` file provides a template for configuring a new installation.

It should:
- Document all required environment variables.
- Provide safe default values where appropriate.
- Use placeholders for secrets.
- Never contain real credentials.

Developers can create their local configuration using:

```bash
cp .env.example .env
```

### 2.3 Settings module

**Location:** `backend/app/core/config.py`

The settings module defines the application's configuration structure.

Current implementation:

```python
from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "Adonis"
    environment: str = "development"
    ollama_url: str = "http://127.0.0.1:11434"
    model: str = "qwen3:4b"
    api_token: str

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_prefix="ADONIS_",
        extra="ignore"
    )

@lru_cache
def get_settings() -> Settings:
    return Settings()
```

The `Settings` class defines the configuration values and their defaults.

The `get_settings()` function uses `lru_cache` to reuse the settings instance instead of repeatedly loading
the configuration.

## 3. Environment variables

The current configuration includes the following variables.

| Variable | Description | Default |
|---|---|---|
| `ADONIS_APP_NAME` | Application name | `Adonis` |
| `ADONIS_ENV` | Runtime environment | `development` |
| `ADONIS_OLLAMA_URL` | Ollama API address | `http://127.0.0.1:11434` |
| `ADONIS_MODEL` | Language model identifier | `qwen3:4b` |
| `ADONIS_API_TOKEN` | API authentication token | Required |

### 3.1 Application name

`ADONIS_APP_NAME` defines the application's configured name.

Example:

```env
ADONIS_APP_NAME=Adonis
```

### 3.2 Runtime environment

`ADONIS_ENV` identifies the environment in which Adonis runs.

Current value:

```env
ADONIS_ENV=development
```

Future environments may include:
- `development`
- `testing`
- `production`

Environment-specific behavior should be introduced deliberately rather than relying on implicit assumptions.

### 3.3 Ollama URL

`ADONIS_OLLAMA_URL` specifies the address of the Ollama API.

Default:

```env
ADONIS_OLLAMA_URL=http://127.0.0.1:11434
```

The configured address must point to an accessible Ollama service.

Keep this service restricted to trusted local access during development.

### 3.4 Language model

`ADONIS_MODEL` specifies the model identifier used by Ollama.

Example:

```env
ADONIS_MODEL=qwen3:4b
```

To use another compatible model:
1. Download it through Ollama.
2. Update `ADONIS_MODEL`.
3. Restart Adonis.
4. Verify that the selected model responds successfully.

For example:

```bash
ollama pull another-model
```

Then update the corresponding value in `.env`.

### 3.5 API authentication token

`ADONIS_API_TOKEN` defines the secret used to authenticate protected API requests.

Generate a token using Python:

```bash
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

Store the generated value in `.env`.

The token must:
- Remain private.
- Never be committed to Git.
- Never be included in model prompts.
- Only be supplied through the appropriate authentication mechanism.

## 4. How configuration is loaded

The current configuration flow is:

1. Adonis starts.
2. The settings module reads environment variables and the `.env` file.
3. Pydantic Settings validates the configuration.
4. `get_settings()` provides the cached settings instance.
5. Application components access the configuration they require.

Environment variables supplied by the operating system can also provide configuration.

## 5. Configuration and the LLM provider

The current `OllamaProvider` implementation reads its Ollama URL and model using `os.getenv()` directly.

This means that although centralized settings exist, the Ollama provider has not yet been fully integrated with
the `Settings` class.

This is a known architectural improvement.

The intended design is for the provider to receive its configuration through a centralized settings mechanism
rather than independently reading environment variables.

## 6. Configuration changes

After modifying `.env`, restart the backend so that the new configuration is loaded.

The current settings function is cached. Changes made while the application is running will not automatically
update the existing settings instance.

For development, restarting the backend is the expected procedure.

## 7. Security considerations

- Never commit `.env`.
- Keep `.env.example` free of real secrets.
- Use strong, randomly generated API tokens.
- Restrict access to local configuration files.
- Avoid printing secrets in logs.
- Do not expose local services to untrusted networks.

## 8. Future configuration improvements

Potential improvements include:

- A dedicated configuration validation command.
- Separate development, testing, and production configurations.
- Centralized provider configuration.
- Configuration profiles for different hardware.
- Database configuration.
- Backup and encryption settings.
- Device authorization settings.
- Tool permission policies.

New configuration variables should be documented here when introduced.

## 9. Maintenance

Update this document whenever configuration variables, defaults, loading mechanisms, or security requirements change.
