# Adonis — Authentication

## 1. Purpose

This document describes the authentication mechanism currently implemented in Adonis.

Authentication is responsible for verifying that an API request possesses the required credentials
 before accessing protected application endpoints.

The current implementation is an initial security measure for local development. It is not yet a complete
 owner identity or device-management system.

## 2. Current authentication architecture

Adonis currently uses HTTP Bearer Token authentication.

The owner configures a secret API token through an environment variable:

`ADONIS_API_TOKEN`

The backend validates this token before allowing access to protected endpoints.

### Authentication flow

```mermaid
flowchart TD
    A[Client Request] --> B[Protected API Endpoint]
    B --> C[Extract Bearer Token]
    C --> D{Token Provided?}
    D -->|No| E[401 Authentication Required]
    D -->|Yes| F[Load Configured Token]
    F --> G{Token Valid?}
    G -->|No| H[401 Invalid Token]
    G -->|Yes| I[Allow Request]
```

## 3. Token configuration

The authentication token is configured in the `.env` file.

Example:

```env
ADONIS_API_TOKEN=your_generated_secret
```

A cryptographically secure token can be generated with Python:

```bash
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

The generated token must be stored securely.

The `.env` file must never be committed to version control or shared publicly.

## 4. Authentication implementation

**Location:** `backend/app/core/security.py`

The current implementation uses:

- FastAPI's `HTTPBearer` security scheme.
- Pydantic Settings to retrieve the configured token.
- Python's `secrets.compare_digest()` to compare credentials.

The validation function performs the following operations:

1. Extracts the bearer credentials.
2. Rejects requests without credentials.
3. Retrieves the configured API token.
4. Compares the supplied token with the configured token.
5. Allows the request if the credentials match.
6. Rejects the request otherwise.

Constant-time comparison helps reduce timing-based information leakage when comparing secret values.

## 5. Protected endpoints

The current authentication requirements are:

| Endpoint | Authentication |
|---|---|
| `GET /health` | Not required |
| `POST /conversations` | Required |
| `GET /conversations/{conversation_id}` | Required |
| `DELETE /conversations/{conversation_id}` | Required |
| `POST /chat` | Required |

The health endpoint is intentionally accessible without authentication so that application availability can be checked.

## 6. Sending authentication credentials

Protected API requests must include the following HTTP header:

```http
Authorization: Bearer YOUR_API_TOKEN
```

For Swagger UI:

1. Open `http://127.0.0.1:8000/docs`.
2. Select the Authorize option.
3. Enter the configured bearer token.
4. Submit the authorization.
5. Test the protected endpoints.

The token must not be included in request bodies or language model prompts.

## 7. Current limitations

The current implementation provides a single shared API token.

It does not yet provide:

- Individual owner accounts.
- Device-specific identities.
- Device registration or authorization.
- Session management.
- Token expiration.
- Token rotation or revocation mechanisms.
- Granular permissions.
- Multi-factor authentication.
- Rate limiting.
- Encrypted network transport for non-local connections.

The current authentication mechanism should therefore be considered suitable only
for the controlled local development environment.

## 8. Security requirements

The following requirements should guide future authentication development:

- Authentication secrets must be generated securely.
- Secrets must not be stored in source code.
- Authentication credentials must never be exposed to the language model.
- Protected endpoints must enforce authentication on the backend.
- Authentication failures must not reveal sensitive configuration details.
- Device access must be explicitly authorized.
- Credentials must be revocable.
- Authentication changes must be auditable.

## 9. Planned authentication architecture

Future versions should introduce a more complete owner and device authentication system.

Potential capabilities include:

### 9.1 Owner identity

Adonis should recognize a single authorized owner rather than treating possession of a shared token
as a complete identity system.

### 9.2 Device authorization

Each authorized device should have its own identity and credentials.

The owner should be able to:
- Register a new device.
- Approve or reject device access.
- Revoke an authorized device.
- Review registered devices.

### 9.3 Session management

A future session mechanism may provide:
- Session creation.
- Session expiration.
- Session revocation.
- Secure credential handling.

### 9.4 Permission management

Authentication establishes who or what is accessing Adonis.

Authorization determines what that identity is allowed to do.

These responsibilities should remain separate.

## 10. Network security

The current development server should remain bound to localhost.

The API and Ollama services should not be exposed to untrusted networks.

If LAN or remote access is introduced later, additional protections will be required, including encrypted transport,
 device authorization, and appropriate network access controls.

## 11. Maintenance

Update this document whenever authentication mechanisms, credential handling, or device access policies change.

Document implemented functionality separately from planned capabilities.
