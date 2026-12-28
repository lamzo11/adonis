# Adonis — Testing Strategy

# Testing Strategy

## 1. Overview

Adonis uses automated tests to verify application behavior, prevent regressions and maintain confidence as the architecture evolves.

The current testing stack consists of:

- **pytest:** Python testing framework.
- **FastAPI TestClient:** Simulates HTTP requests against the application.
- **pytest-cov:** Measures code coverage.
- **HTTPX MockTransport:** Simulates HTTP communication with external services such as Ollama.

Tests are designed to run without requiring a running Ollama server or an actual language model.

## 2. Test Structure

Tests are maintained in the root `tests/` directory.

```text
tests/
├── __init__.py
├── conftest.py
├── test_security.py
├── test_conversations.py
└── test_ollama.py
```

### Shared fixtures

`conftest.py` contains reusable pytest fixtures.

The shared test client:

- Configures a temporary API token.
- Clears cached application settings.
- Resets conversation data between tests.
- Replaces the LLM provider response with a predictable mock.
- Cleans up after execution.

An authentication fixture provides the bearer token used by protected API requests.

## 3. Current Test Coverage

### Authentication

`test_security.py` verifies:

- Public access to the health endpoint.
- Rejection of requests without an API token.
- Rejection of invalid API tokens.
- Successful access with a valid API token.

### Conversation management

`test_conversations.py` verifies:

- Conversation creation.
- Retrieval of an empty conversation.
- Message submission and response handling.
- Conversation history persistence during application runtime.
- Isolation between conversations.
- Conversation deletion.
- Handling of nonexistent conversations.
- Validation of missing and empty messages.
- Handling of LLM provider failures.
- Preservation of conversation history when provider requests fail.

### Ollama provider

`test_ollama.py` verifies:

- HTTP request construction.
- Model selection and message forwarding.
- Extraction of assistant responses.
- Propagation of HTTP errors.

HTTPX MockTransport is used to simulate Ollama responses without making actual network requests.

## 4. Running Tests

Install development dependencies:

```bash
pip install -r requirements-dev.txt
```

Run the complete test suite:

```bash
pytest -v
```

The project uses `pytest.ini` to configure test discovery and coverage reporting automatically.

## 5. Coverage Configuration

The current configuration measures coverage across `backend.app`.

It displays uncovered lines and enforces a minimum coverage threshold of 90%.

Current configuration:

```ini
[pytest]
testpaths = tests
python_files = test_*.py
addopts =
    --cov=backend.app
    --cov-report=term-missing
    --cov-fail-under=90
```

Run the tests to generate the coverage report:

```bash
pytest
```

Coverage is a useful indicator, but it does not guarantee that every possible application behavior is correct. Tests should prioritize meaningful application behavior and important failure scenarios.

## 6. Testing Principles

- Tests must be repeatable and independent of external services whenever possible.
- External dependencies should be mocked when testing application logic.
- Security-sensitive behavior must have dedicated tests.
- Error handling and invalid inputs should be tested explicitly.
- Tests should not depend on production credentials or personal data.
- New features should include appropriate automated tests.
- Changes to existing behavior should be accompanied by updated tests.

## 7. Future Improvements

The testing strategy will evolve alongside Adonis.

Planned improvements include:

- Additional unit tests for new components.
- Integration tests for persistent storage.
- Tests for the future security gateway and owner approval workflow.
- Tests for document processing and retrieval.
- Tests for voice and automation components.
- Performance and load testing.
- Continuous integration through GitHub Actions.

Only implemented tests should be described as completed capabilities.
