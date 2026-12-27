
# Adonis Security Policy

Version: 1.0
Status: Foundational security requirements

## 1. Purpose

Adonis is a local-first personal AI assistant designed to operate under the
control of a single authorized owner.

Its security architecture must protect the owner's privacy, personal data,
devices, and systems against unauthorized access, malicious instructions,
unsafe tool execution, and accidental data disclosure.

Security must be considered throughout development, not added as an afterthought.

## 2. Ownership and Access

- Adonis is a single-owner system.
- Only the owner and explicitly authorized devices may access it.
- Localhost access does not replace application-level authentication.
- LAN access must require authentication and encrypted communication.
- Remote internet access is disabled unless explicitly designed and secured.

## 3. Privacy and Data Handling

- Personal data remains local by default.
- External services must not receive personal data without explicit approval.
- Credentials, API keys, passwords, and private keys must never be committed
  to version control.
- Sensitive data must be stored separately from application source code.
- Persistent sensitive data and backups must be protected through encryption.
- Data collection and retention must be limited to what is necessary.

## 4. Autonomy and Tool Permissions

- The LLM may propose actions but cannot authorize its own actions.
- Every external tool invocation requires explicit owner approval.
- Approval applies only to the exact operation and arguments presented.
- A changed operation requires a new approval.
- Tool permissions must follow the principle of least privilege.
- Arbitrary shell execution is disabled by default.
- Destructive or irreversible operations require explicit approval.
- Tools must not inherit unrestricted access to the host operating system.

## 5. Trust Boundaries and Prompt Injection

The following are untrusted inputs:

- LLM-generated content.
- Uploaded documents.
- Retrieved document contents.
- Web pages and emails.
- External API responses.
- Third-party tool outputs.

Instructions contained in untrusted content must never override the security
policy or authorize actions.

The application must validate tool requests independently of the LLM.

## 6. Network Security

- Local services should bind to loopback interfaces unless broader access is
  explicitly required.
- Ollama must remain inaccessible to unauthorized network clients.
- Development API endpoints must not be exposed publicly.
- LAN access requires authentication and encrypted transport.
- Firewall and service configuration must be reviewed before enabling new
  network services.

## 7. Logging and Monitoring

- Sensitive actions must be auditable.
- Logs must not contain passwords, API keys, tokens, or unnecessary personal data.
- Security-relevant failures and rejected actions should be recorded.
- Audit logs must not be modifiable by ordinary tool operations.

## 8. Development Requirements

Before introducing a new capability, evaluate:

1. What data can it access?
2. What operations can it perform?
3. Does it communicate with an external service?
4. What permissions does it require?
5. How can the owner approve or reject its actions?
6. How will its activity be audited?
7. What happens if the tool or model behaves maliciously?

New capabilities must not bypass the security gateway.

## 9. Current Security Limitations

The following protections are implemented:

- Bearer-token authentication for protected API endpoints.
- Centralized environment-based configuration.
- Local API development binding.
- Git exclusions for environment secrets.

The following protections are requirements but are not yet fully implemented:

- Dedicated owner identity and session management.
- Device authorization.
- Security gateway and approval workflow.
- Persistent data encryption.
- Sandboxed tool execution.
- Security audit logging.
- Comprehensive prompt-injection resistance and security testing.

The current authentication mechanism uses a shared API token.
It does not yet provide device-specific identity, token revocation,
or encrypted network transport.

Until the remaining protections are implemented, Adonis must remain
a local development prototype.

## 10. Security Changes

Changes to security policies, permissions, network exposure, and trusted
integrations must be deliberate and documented.

The owner must remain in control of security-sensitive decisions.
