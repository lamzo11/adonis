# Adonis — Testing Strategy

## 1. Purpose

This document defines the testing strategy for Adonis.

The objective is to ensure that application components behave correctly, security controls are enforced,
and new functionality does not introduce regressions.

Testing should be part of the development process rather than something performed only after implementation.

This document distinguishes between verification already performed manually and the automated
testing strategy planned for future development.

## 2. Testing principles

All tests should follow these principles:

- **Reliability:** Tests should produce consistent results.
- **Isolation:** Components should be testable independently.
- **Reproducibility:** Developers should be able to run tests locally.
- **Security:** Authentication, authorization, and data protection must be tested.
- **Maintainability:** Tests should remain understandable and easy to update.
- **Independence:** Unit tests should not require external services.

## 3. Testing categories

### 3.1 Unit testing

Unit tests verify individual functions, classes, and components independently.

Examples:

- Testing conversation creation.
- Testing message insertion.
- Testing conversation deletion.
- Testing configuration validation.
- Testing API token validation.

Unit tests should use controlled inputs and avoid unnecessary external dependencies.

### 3.2 Integration testing

Integration tests verify that multiple components work correctly together.

Examples:

- FastAPI communicating with the conversation manager.
- Backend communication with the Ollama provider.
- Authentication dependencies protecting API endpoints.
- Conversation history being correctly passed to the language model.

External services should be isolated or mocked where practical.

### 3.3 API testing

API tests verify the behavior exposed through HTTP endpoints.

They should cover:

- Successful requests.
- Missing authentication credentials.
- Invalid credentials.
- Invalid request bodies.
- Missing conversations.
- Provider failures.
- Correct response structures and status codes.

### 3.4 Security testing

Security tests verify that Adonis enforces its security requirements.

Examples:

- Unauthorized requests are rejected.
- Secrets are not exposed in API responses.
- Protected endpoints cannot bypass authentication.
- Untrusted input cannot bypass authorization.
- Future tool operations require explicit owner approval.
- Approval cannot be reused for modified operations.

### 3.5 Regression testing

Regression tests ensure that previously working functionality continues to work after code changes.

Whenever a bug is fixed, a test should ideally be added to prevent the same issue from returning.

## 4. Testing tools

The following tools are recommended for the project.

| Tool | Purpose | Status |
|---|---|---|
| Pytest | Python test framework | Planned |
| HTTPX | HTTP requests and API testing | Installed |
| FastAPI TestClient | Testing FastAPI endpoints | Available through FastAPI's testing dependencies |
| Mocks | Isolating external dependencies | Planned |
| Ruff | Python linting and formatting | Planned |
| GitHub Actions | Continuous integration | Planned |

The automated testing framework has not yet been fully established.

## 5. Proposed test structure

The following structure is proposed for future automated tests:

```text
adonis/
├── backend/
│   └── app/
│       ├── core/
│       ├── intelligence/
│       ├── memory/
│       └── main.py
│
└── tests/
    ├── unit/
    │   ├── test_config.py
    │   ├── test_security.py
    │   └── test_conversation.py
    │
    ├── integration/
    │   ├── test_chat_flow.py
    │   └── test_ollama_provider.py
    │
    └── api/
        ├── test_health.py
        ├── test_conversations.py
        └── test_chat.py
```

This is a proposed structure, not an existing test suite.

## 6. Current functionality to test

### 6.1 Health endpoint

Verify that:

- The backend starts successfully.
- `GET /health` returns HTTP 200.
- The response identifies Adonis as online.

### 6.2 Authentication

Verify that:

- Requests without a token return HTTP 401.
- Requests with an incorrect token return HTTP 401.
- Requests with the correct token are accepted.

The health endpoint should remain accessible without authentication.

### 6.3 Conversation management

Verify that:

- A conversation can be created.
- Each conversation receives a unique identifier.
- Conversation history can be retrieved.
- Messages are appended correctly.
- Conversations can be deleted.
- Deleted or unknown conversations return HTTP 404.

### 6.4 Chat functionality

Verify that:

- A valid message reaches the LLM provider.
- The provider returns a response.
- User and assistant messages are stored in the correct order.
- Previous messages are included in subsequent requests.
- Different conversations remain isolated.
- Provider failures return HTTP 503.

### 6.5 Configuration

Verify that:

- Required configuration values are loaded.
- Missing required secrets are detected.
- Default values are applied correctly.
- Environment-specific configuration is handled consistently.

## 7. Previously verified behavior

The following functionality has already been manually exercised during development:

- Backend health check.
- Conversation creation.
- Conversation history retrieval.
- Chat requests.
- Contextual recall within a conversation.
- Isolation between separate conversations.
- Conversation deletion.
- HTTP 404 for deleted conversations.
- Authentication with missing, incorrect, and valid bearer tokens.

These checks have been performed manually. They should eventually be converted into repeatable automated tests.

## 8. Running automated tests

Once Pytest is integrated, the expected workflow will be:

Install the testing dependencies:

```bash
pip install pytest pytest-asyncio
```

Run the complete test suite:

```bash
pytest
```

Run a specific test file:

```bash
pytest tests/unit/test_conversation.py
```

Run tests with detailed output:

```bash
pytest -v
```

These commands describe the planned testing workflow. They should only be considered operational after
the test suite and its dependencies have been configured.

## 9. Test isolation

Tests should not depend on a developer's personal environment.

In particular:

- Use dedicated test configuration.
- Never use production credentials.
- Avoid modifying real personal data.
- Mock Ollama when testing unrelated application components.
- Use temporary storage for database tests.
- Ensure tests clean up resources they create.

Integration tests requiring Ollama should be clearly separated from tests that can run independently.

## 10. Continuous integration

A future CI pipeline should automatically perform quality checks whenever changes are pushed or submitted for review.

The proposed pipeline includes:

1. Install the supported Python version.
2. Install project dependencies.
3. Run formatting and linting checks.
4. Run automated tests.
5. Report failures.
6. Prevent changes from being considered ready when required checks fail.

GitHub Actions is a candidate for implementing this workflow.

## 11. Definition of done

A development task should not be considered complete until:

- The implementation satisfies its requirements.
- Relevant tests have been executed.
- Existing functionality has not regressed.
- Security implications have been reviewed.
- Documentation has been updated where necessary.
- The final Git diff has been reviewed.

For security-sensitive functionality, additional tests should verify unauthorized and unexpected operations
are rejected.

## 12. Future testing improvements

The testing strategy should evolve alongside Adonis.

Planned improvements include:

- Establishing the Pytest test suite.
- Introducing test fixtures.
- Mocking LLM providers.
- Testing persistent storage.
- Testing the security gateway.
- Testing exact-operation approval.
- Testing prompt-injection resistance.
- Testing backup and restoration.
- Introducing automated CI checks.
- Measuring code coverage.

## 13. Maintenance

Update this document whenever testing tools, test organization, CI requirements, or quality standards change.

Testing documentation must reflect the actual capabilities of the project's test infrastructure.
