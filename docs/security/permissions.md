# Adonis — Permissions and Access Control

## 1. Purpose

This document defines the permission model governing access to Adonis capabilities, resources,
 and external integrations.

The objective is to ensure that the owner remains in control of what Adonis can access and what actions it can perform.

The permission system must be enforced by the application backend. The language model must never be responsible
 for granting itself permissions.

This document describes the intended permission model and distinguishes it from the current implementation.

## 2. Core principles

### 2.1 Owner control

The owner retains control over application capabilities, data access, and external actions.

No external action should be performed without the required authorization.

### 2.2 Least privilege

Each component should receive only the permissions necessary to perform its assigned responsibilities.

Access to files, services, devices, and external applications must not be unrestricted.

### 2.3 Explicit authorization

External actions require explicit owner approval.

Approval must apply only to the exact operation and arguments presented to the owner.

If the operation or its arguments change, a new approval is required.

### 2.4 Separation of responsibilities

The following responsibilities must remain separate:

- Authentication identifies the accessing user or device.
- Authorization determines which operations are permitted.
- The security gateway validates and controls tool execution.
- The language model interprets requests and proposes actions.

The language model must not bypass these controls.

## 3. Permission categories

The following categories describe the intended permission model.

| Category | Description | Intended control |
|---|---|---|
| Application access | Access to Adonis itself | Owner authentication |
| Conversation access | Access to conversation data | Backend authorization |
| Memory access | Reading or modifying personal memory | Explicit access policies |
| Document access | Reading or processing documents | Restricted resource access |
| Local tool access | Interaction with local capabilities | Permission checks and approval |
| External service access | Interaction with external applications or services | Explicit owner approval |
| Device access | Access through registered devices | Device authorization |

These categories are conceptual. A granular permission engine has not yet been implemented.

## 4. External action approval model

Every external tool action must require owner approval.

The intended workflow is:

```mermaid
flowchart TD
    A[User Request] --> B[Language Model]
    B --> C[Proposed Action]
    C --> D[Security Gateway]
    D --> E[Validate Operation and Arguments]
    E --> F[Present Approval Request]
    F --> G{Owner Approves?}
    G -->|No| H[Reject Action]
    G -->|Yes| I[Execute Exact Approved Action]
    I --> J[Validate Result]
    J --> K[Return Result to Assistant]
    I --> L[Audit Log]
    H --> L
```

### 4.1 Action proposal

The language model may interpret a request and propose an action.

A proposal is not authorization.

### 4.2 Validation

Before requesting approval, the security gateway must validate:

- The requested tool exists.
- The operation is supported.
- The arguments conform to the tool's schema.
- The requested resources are within the permitted scope.
- The operation does not violate security policies.

Invalid proposals must be rejected.

### 4.3 Owner approval

The owner must receive a clear description of the proposed action.

The approval request should identify:

- The tool or service.
- The exact operation.
- The arguments.
- The resources affected.
- Any relevant consequences.

Approval must be explicit.

Silence, ambiguity, or a lack of response must not be interpreted as approval.

### 4.4 Exact-operation authorization

Approval applies only to the operation and arguments that were presented.

For example, approval to send a message to one recipient does not authorize sending it to another recipient.

Any modification to the operation or its arguments requires a new approval.

### 4.5 Execution and result handling

After approval:

1. The security gateway authorizes the exact operation.
2. The execution environment invokes the selected tool.
3. The result is validated.
4. The result is returned to the assistant.
5. The action and its outcome are recorded in the audit log.

Execution failures must be reported accurately. An approved action must not be treated as successfully completed
 until its result confirms success.

## 5. Permission enforcement

Permission checks must be performed by trusted backend components.

The following requirements apply:

- The frontend must not be the sole enforcement point.
- The language model must not be able to modify permission policies.
- Tools must not be able to grant themselves additional permissions.
- Authorization must be checked at execution time.
- Resource access must be restricted to explicitly permitted scopes.
- Untrusted tool results must not be treated as authorization instructions.

## 6. Denied operations

Adonis must reject operations that:

- Have not received the required approval.
- Exceed the authorized scope.
- Contain invalid or unexpected arguments.
- Attempt to bypass security controls.
- Violate configured permission policies.
- Request unauthorized access to credentials or personal data.

Rejected operations should not be executed.

## 7. Current implementation status

The current Adonis prototype has basic bearer-token authentication for protected API endpoints.

However, the following capabilities have not yet been implemented:

- Granular permission management.
- Device-specific authorization.
- Security gateway.
- Tool registration and execution controls.
- Owner approval interface.
- Exact-operation approval enforcement.
- Permission revocation.
- Security audit logging.

The current API token should not be interpreted as a complete permission system.

## 8. Planned permission architecture

The future implementation should introduce dedicated components for:

### 8.1 Permission policies

Define which capabilities and resources are available to authorized identities.

### 8.2 Security gateway

Validate proposed operations and enforce authorization before execution.

### 8.3 Approval manager

Present pending operations to the owner and record approval or rejection.

### 8.4 Tool registry

Maintain an explicit list of available tools, their schemas, capabilities, and restrictions.

### 8.5 Audit logging

Record authorization decisions and execution outcomes without unnecessarily exposing sensitive information.

## 9. Security requirements

The permission system must satisfy the following requirements:

1. Default to denying unauthorized operations.
2. Require explicit approval for every external tool action.
3. Bind approval to the exact operation and arguments.
4. Enforce authorization independently of the language model.
5. Restrict tools to the minimum necessary permissions.
6. Validate inputs and outputs.
7. Record security-relevant decisions.
8. Allow the owner to revoke access.
9. Prevent untrusted content from changing permission policies.

## 10. Future considerations

As Adonis evolves, the permission model may be extended to cover:

- Temporary permissions.
- Per-device policies.
- Read-only and write permissions.
- File and directory scopes.
- Network access restrictions.
- Tool-specific execution limits.
- Resource quotas.
- Approval expiration.
- Emergency access revocation.

These capabilities must preserve the principle that the owner remains the ultimate authority.

## 11. Maintenance

Update this document whenever permission categories, authorization policies, approval workflows,
or enforcement mechanisms change.

Clearly distinguish implemented controls from proposed security requirements.
