# Adonis — Troubleshooting Guide

## 1. Introduction

This guide covers common problems encountered when installing, configuring, and running Adonis.

It focuses on the current development environment: Ubuntu 24.04, Python, FastAPI, and Ollama.

## 2. Python environment issues

### 2.1 Virtual environment is not activated

**Symptoms:**
- Python cannot find installed packages.
- Imports fail even though dependencies were installed previously.
- Commands use the system Python instead of the project environment.

**Solution:**

From the repository root:

```bash
source .venv/bin/activate
```

Verify the active Python executable:

```bash
which python
```

It should point to the Python executable inside the project's `.venv` directory.

### 2.2 Missing Python package

**Symptoms:**

An error such as:

```text
ModuleNotFoundError: No module named 'package_name'
```

**Solution:**

Activate the virtual environment and install the missing dependency:

```bash
python -m pip install package_name
```

Check installed packages:

```bash
python -m pip list
```

### 2.3 Python version mismatch

**Symptoms:**

A dependency or application feature fails because the Python version is unsupported.

**Solution:**

Check the Python version:

```bash
python --version
```

The current development target is Python 3.12 or later.

## 3. Ollama issues

### 3.1 Ollama is unavailable

**Symptoms:**

The backend returns an error indicating that the LLM provider is unavailable.

**Possible causes:**
- Ollama is not running.
- The configured URL is incorrect.
- The local service is unreachable.

**Solution:**

Check the installed version:

```bash
ollama --version
```

Check available models:

```bash
ollama list
```

Test the local API:

```bash
curl http://127.0.0.1:11434/api/tags
```

If the service is unavailable, start Ollama using the appropriate method for your installation.

### 3.2 Model not found

**Symptoms:**

Ollama reports that the configured model is unavailable.

**Solution:**

Check the configured model in `.env`:

```env
ADONIS_MODEL=qwen3:4b
```

Download it if necessary:

```bash
ollama pull qwen3:4b
```

Verify that it appears in:

```bash
ollama list
```

### 3.3 Slow model responses

**Possible causes:**
- Limited available RAM.
- GPU memory constraints.
- CPU inference instead of GPU acceleration.
- A model that is too large for the available hardware.
- Other applications consuming system resources.

**Recommended checks:**

Monitor system resources:

```bash
free -h
```

If NVIDIA GPU monitoring is available:

```bash
nvidia-smi
```

Consider using a smaller compatible model if the current model exceeds available resources.

## 4. FastAPI issues

### 4.1 Backend fails to start

**Symptoms:**

Uvicorn exits with an error or cannot import the application.

**Solution:**

Verify:
- You are in the repository root.
- The virtual environment is activated.
- Required dependencies are installed.
- The application module path is correct.

Start the backend with:

```bash
python -m uvicorn backend.app.main:app --reload
```

### 4.2 Port already in use

**Symptoms:**

Uvicorn reports that the address or port is already in use.

**Solution:**

Check which process is listening on port 8000:

```bash
ss -lntp | grep 8000
```

Stop the previous development server if appropriate.

Alternatively, use another development port:

```bash
python -m uvicorn backend.app.main:app --reload --port 8001
```

### 4.3 Health endpoint unavailable

Open:

```text
http://127.0.0.1:8000/health
```

If it does not respond:
1. Check whether Uvicorn is running.
2. Review the terminal output for errors.
3. Confirm the expected port.
4. Check that the request uses the correct address.

## 5. Authentication issues

### 5.1 HTTP 401 — Authentication required

**Cause:**

The request did not include a bearer token.

**Solution:**

Open the Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

Use the `Authorize` button and provide the configured token.

### 5.2 HTTP 401 — Invalid authentication token

**Possible causes:**
- The supplied token does not match `.env`.
- The local environment file contains an incorrect value.
- The application is using an older cached configuration.

**Solution:**

Check that:
- `.env` exists in the repository root.
- `ADONIS_API_TOKEN` is configured.
- The token supplied to Swagger matches the configured value.

Restart the backend after configuration changes.

Never include the actual token in logs, screenshots, or support requests.

## 6. Conversation issues

### 6.1 Conversation not found — HTTP 404

**Cause:**

The supplied conversation ID does not exist in the current backend process.

**Possible explanations:**
- The ID was copied incorrectly.
- The conversation was deleted.
- The backend was restarted.

**Solution:**

Create a new conversation through:

```text
POST /conversations
```

Use the returned conversation ID for subsequent requests.

### 6.2 Conversation history disappears after restart

**Cause:**

The current `ConversationManager` stores conversation data in RAM.

**Explanation:**

Restarting the backend process clears the in-memory dictionary.

Persistent storage has not yet been implemented.

This is an expected limitation of the current version, not necessarily a malfunction.

## 7. Configuration issues

### 7.1 Missing required settings

**Symptoms:**

The application fails during startup because a required setting is missing.

**Solution:**

Check that `.env` exists and contains the required configuration variables.

In particular:

```env
ADONIS_API_TOKEN=your_generated_secret
```

### 7.2 Configuration changes are not applied

**Cause:**

The application uses cached settings and does not automatically reload every configuration value.

**Solution:**

Stop and restart the backend after modifying `.env`.

## 8. Git and repository issues

### 8.1 Unexpected files appear in Git status

Check:

```bash
git status
```

Review `.gitignore` before staging files.

Never commit:
- `.env`
- API tokens
- Private credentials
- Local conversation databases
- Personal documents
- Private model data

### 8.2 Accidentally staged a sensitive file

Unstage the file before committing:

```bash
git restore --staged path/to/file
```

If a secret has already been committed or pushed, removing the file in a later commit is not sufficient.
Rotate the exposed credential and follow the repository's secret-removal procedure.

## 9. Diagnostic information

When reporting an issue, provide relevant diagnostic information such as:

- Operating system and version.
- Python version.
- Ollama version.
- Adonis commit or version.
- Relevant error messages.
- Steps required to reproduce the issue.

Remove secrets, personal information, and sensitive conversation content before sharing logs.

## 10. Known limitations

The following limitations are expected in the current development version:

- Conversations are stored in RAM.
- There is no persistent database.
- Long-term memory is not implemented.
- There is no frontend dashboard.
- Device-specific authentication is not implemented.
- The security gateway and tool approval workflow are not implemented.
- Centralized error handling is incomplete.

## 11. Getting additional help

Before reporting an issue:

1. Review this guide.
2. Check the installation and configuration guides.
3. Inspect the backend terminal output.
4. Verify that Ollama is reachable.
5. Confirm that the local environment is configured correctly.

Include reproducible steps and relevant sanitized error messages when opening an issue.
