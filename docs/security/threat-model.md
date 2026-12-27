# Adonis — Threat Model

## 1. Purpose

This document identifies potential security threats affecting Adonis, the assets that require protection,
and the controls intended to mitigate associated risks.

Adonis is designed as a local-first personal assistant. Its security model must account for both local and
network-based threats, especially as the application gains access to personal information and external tools.

This threat model describes the current prototype, its known limitations, and the security requirements
for future development.

## 2. System overview

Adonis currently consists of:

- A FastAPI backend.
- A locally hosted Ollama inference server.
- A language model accessed through Ollama.
- An in-memory conversation manager.
- Environment-based application configuration.
- Bearer-token authentication for protected API endpoints.

Future components may include persistent storage, document processing, long-term memory, device authorization,
 and external tool integrations.

## 3. Assets to protect

The following assets require protection.

| Asset | Description | Security importance |
|---|---|---|
| API token | Credential used to access protected endpoints | High |
| Conversations | User messages and assistant responses | High |
| Long-term memory | Future persistent personal information | High |
| Documents | Future locally processed personal files | High |
| Application configuration | Runtime settings and service configuration | Medium to high |
| Device credentials | Future authorized-device identities | High |
| External service credentials | Future integration credentials | High |
| Audit records | Records of security decisions and actions | Medium to high |

## 4. Trust boundaries

Adonis must distinguish between trusted application components and untrusted input or external systems.

Important trust boundaries include:

### 4.1 Client to backend

Requests arriving at the API must be authenticated where required and validated before processing.

### 4.2 Backend to language model

Language model outputs must be treated as generated content, not trusted application instructions.

The model must not be able to bypass backend security controls.

### 4.3 Documents and external content

Documents, emails, web pages, and other imported content must be treated as untrusted data.

Instructions embedded in such content must not automatically become instructions for Adonis to execute.

### 4.4 Backend to external tools

Future external integrations must be isolated behind a security gateway and explicit owner-approval workflow.

### 4.5 Application to local storage

Persistent data must be protected against unauthorized access, modification, and disclosure.

## 5. Threat categories

### 5.1 Unauthorized API access

**Threat:** An unauthorized party gains access to the backend.

**Potential causes:**
- API token disclosure.
- Weak authentication.
- Accidental network exposure.
- Compromised authorized devices.

**Mitigations:**
- Strong generated credentials.
- Authentication on protected endpoints.
- Restricted network binding.
- Device-specific authorization in future versions.
- Credential revocation mechanisms.

### 5.2 Credential exposure

**Threat:** Sensitive credentials are exposed through source code, logs, configuration files, or version control.

**Potential causes:**
- Accidentally committing `.env`.
- Printing secrets in logs.
- Sharing configuration screenshots.
- Improper handling of future integration credentials.

**Mitigations:**
- Keep secrets outside source code.
- Exclude `.env` from Git.
- Avoid logging sensitive values.
- Rotate exposed credentials.
- Use secure credential storage as integrations are introduced.

### 5.3 Prompt injection

**Threat:** Malicious instructions embedded in user input, documents, or external content manipulate the assistant
 into performing unintended actions.

**Potential causes:**
- Malicious documents.
- Instructions embedded in retrieved content.
- Untrusted external tool responses.
- Attempts to override system policies.

**Mitigations:**
- Treat imported content as untrusted data.
- Keep authorization outside the language model.
- Validate tool operations independently.
- Require explicit owner approval for external actions.
- Restrict tools to narrowly defined capabilities.

Prompt instructions alone must not be considered a security boundary.

### 5.4 Unauthorized tool execution

**Threat:** The assistant or an external component performs an action without appropriate authorization.

**Potential causes:**
- Unrestricted tool execution.
- Weak permission checks.
- Approval bypass.
- Reuse of approval after operation arguments have changed.

**Mitigations:**
- Dedicated security gateway.
- Default-deny authorization.
- Exact-operation approval.
- Backend-side enforcement.
- Restricted execution environments.
- Audit logging.

### 5.5 Malicious or compromised dependencies

**Threat:** A compromised third-party package introduces malicious behavior into Adonis.

**Potential causes:**
- Unverified dependencies.
- Compromised package maintainers.
- Dependency confusion.
- Uncontrolled automatic updates.

**Mitigations:**
- Minimize dependencies.
- Use trusted package sources.
- Pin dependency versions.
- Review dependency changes.
- Maintain dependency inventories.
- Update dependencies deliberately.

### 5.6 Local data exposure

**Threat:** Personal information becomes accessible to unauthorized local processes or users.

**Potential causes:**
- Insecure file permissions.
- Unencrypted persistent storage.
- Exposed backups.
- Improper data deletion.

**Mitigations:**
- Restrict file permissions.
- Encrypt sensitive persistent data.
- Encrypt external backups.
- Apply explicit retention and deletion policies.
- Avoid storing unnecessary personal information.

### 5.7 Denial of service

**Threat:** Adonis becomes unavailable because of excessive or malformed requests or resource exhaustion.

**Potential causes:**
- Excessive API requests.
- Very large inputs.
- Resource-intensive inference.
- Uncontrolled background processes.

**Mitigations:**
- Input validation.
- Request size limits.
- Rate limiting in future versions.
- Resource monitoring.
- Execution timeouts.
- Controlled background workloads.

## 6. Threat analysis summary

| Threat | Potential impact | Current protection | Future improvement |
|---|---|---|---|
| Unauthorized API access | Unauthorized application access | Shared bearer token | Device-specific authentication |
| Credential exposure | Account or service compromise | `.env` Git exclusion | Secure credential management |
| Prompt injection | Manipulation of assistant behavior | Architectural security principles | Security gateway and adversarial testing |
| Unauthorized tool execution | Unintended external actions | No tool execution implemented | Approval and authorization enforcement |
| Malicious dependencies | Application compromise | Standard package installation | Dependency pinning and review |
| Local data exposure | Disclosure of personal information | Limited in-memory storage | Encryption and access controls |
| Denial of service | Service unavailability | Request validation and model timeout | Rate limiting and resource controls |

## 7. Security assumptions

The current development environment assumes:

- The owner controls the local machine.
- The backend is accessible only through localhost.
- Ollama is a locally hosted service.
- The API token remains private.
- No external tool execution is currently available.

These assumptions must be revisited before introducing LAN access, remote access, or integrations
with external services.

## 8. Current security limitations

Adonis is not yet a production-ready security platform.

The following protections are incomplete or not implemented:

- Dedicated owner identity management.
- Device authorization.
- Token expiration and revocation.
- Persistent data encryption.
- Security gateway.
- Explicit approval workflow.
- Sandboxed tool execution.
- Security audit logging.
- Rate limiting.
- Centralized security monitoring.
- Comprehensive prompt-injection testing.
- Dependency vulnerability monitoring.

## 9. Security development priorities

The following priorities should guide implementation:

1. Maintain secure local-only access during development.
2. Improve configuration and credential management.
3. Introduce persistent storage with appropriate protections.
4. Implement owner and device authorization.
5. Build the security gateway.
6. Enforce exact-operation approval for external tools.
7. Introduce sandboxed execution.
8. Add security audit logging.
9. Test against prompt injection and malicious inputs.
10. Review the threat model whenever major capabilities are introduced.

## 10. Incident response principles

If a security incident is suspected:

1. Stop affected services or disable the affected integration.
2. Revoke or rotate compromised credentials.
3. Identify the affected resources.
4. Review available logs and system state.
5. Remove unauthorized access.
6. Restore trusted data where necessary.
7. Document the incident and its resolution.
8. Review the threat model and improve relevant controls.

## 11. Maintenance

This threat model must evolve alongside the application.

Every significant new capability should trigger a review of:

- New assets.
- New trust boundaries.
- New attack surfaces.
- New external dependencies.
- New permission requirements.
- Existing mitigation effectiveness.

A security control must only be marked as implemented after it has been developed and tested.
