# ADR 0002: Hybrid Storage Architecture

- **Status:** Accepted
- **Date:** 2026-12-27
- **Decision owners:** Adonis project owner

## 1. Context

Adonis is designed to manage personal information, including conversations, memories, documents, and application data.

This information must remain under the owner's control while also being protected against accidental loss.

A storage architecture based exclusively on external services would introduce unnecessary dependencies
and expose personal data to additional systems.

However, relying exclusively on a single local device creates another risk: hardware failure,
accidental deletion, or device loss could result in permanent data loss.

Adonis therefore requires a storage strategy that combines local operational storage with secure backup capabilities.

## 2. Decision

Adonis will use a **hybrid storage architecture**.

The architecture consists of two complementary storage layers:

1. **Local operational storage:** Used for normal application operations and primary data management.
2. **Encrypted external backups:** Used to protect selected data against local hardware failure or data loss.

Local storage remains the primary source of operational data.

External backups are supplementary and must not become a mandatory dependency for normal application operation.

## 3. Local operational storage

### 3.1 Purpose

Local storage will contain the data required for Adonis to operate.

Potential data categories include:

- Conversation histories.
- Long-term memory records.
- Document metadata and indexes.
- Application configuration.
- User preferences.
- Other application-managed information.

### 3.2 Storage technology

SQLite is the initial candidate for structured operational data.

It offers:
- Local database storage.
- No separate database server requirement.
- Transaction support.
- Portability.
- Integration with Python.

Other storage technologies may be introduced when justified by specific requirements.

### 3.3 Storage principles

Local operational storage should:

- Remain accessible without internet connectivity.
- Use clearly defined data structures.
- Support reliable updates and deletion.
- Protect sensitive information.
- Avoid unnecessary duplication.
- Provide mechanisms for future backup and restoration.

## 4. Encrypted external backups

### 4.1 Purpose

External backups provide additional protection against data loss.

They may be stored on an owner-selected destination, such as:

- An external storage device.
- A separate computer or local server.
- An owner-controlled remote storage service.

The selected destination must not become an uncontrolled source of application access.

### 4.2 Encryption requirements

Sensitive data must be encrypted before being transferred to external storage.

The backup system should:

- Use established cryptographic standards.
- Protect encryption keys separately from backup files.
- Verify backup integrity.
- Avoid exposing plaintext personal information to storage providers.
- Support controlled restoration.

Encryption and decryption responsibilities must remain under the owner's control.

### 4.3 Backup configuration

Backup operations must be explicitly configured by the owner.

Future configuration options may include:

- Backup destination.
- Backup frequency.
- Data categories included.
- Retention period.
- Encryption key management.
- Backup verification.
- Restoration procedures.

## 5. Data flow

The intended backup architecture follows this sequence:

```mermaid
flowchart TD
    A[Adonis Application] --> B[Local Operational Storage]
    B --> C[Backup Preparation]
    C --> D[Data Selection]
    D --> E[Encryption]
    E --> F[Integrity Verification]
    F --> G[External Backup Destination]
    G --> H[Backup Verification]
```

Restoration follows the reverse process:

1. Retrieve the selected backup.
2. Verify its integrity.
3. Decrypt it using the appropriate owner-controlled key.
4. Validate the restored data.
5. Restore it to the local storage environment.

## 6. Alternatives considered

### 6.1 External storage as the primary storage layer

**Advantages:**
- Accessible across multiple devices.
- Easier centralized synchronization.
- Reduced dependency on a single local device.

**Disadvantages:**
- Greater reliance on internet connectivity.
- Additional exposure of personal data.
- Potential recurring costs.
- Dependence on external providers.

**Decision:** Rejected as the primary storage architecture.

### 6.2 Local-only storage

**Advantages:**
- Maximum local control.
- No external storage dependency.
- Simpler offline operation.

**Disadvantages:**
- Vulnerability to device failure.
- Greater risk of permanent data loss.
- More limited recovery options.

**Decision:** Rejected as the only storage strategy.

### 6.3 Hybrid storage

**Advantages:**
- Local-first operation.
- Additional resilience through backups.
- Flexibility in choosing backup destinations.
- Better separation between operational storage and disaster recovery.

**Disadvantages:**
- More complex backup management.
- Encryption key management requirements.
- Additional restoration and integrity testing.

**Decision:** Accepted.

## 7. Security considerations

The hybrid storage architecture introduces additional security responsibilities.

The following requirements apply:

- Backups must be encrypted before external transfer.
- Encryption keys must not be stored alongside unprotected backups.
- Backup destinations must be explicitly authorized.
- Backup operations must not expose credentials.
- Restoration must verify data integrity.
- Access to local operational storage must be restricted.
- Data deletion policies must account for retained backups.

Deleting a local record does not automatically guarantee that all historical backup copies have been erased.
Backup retention and deletion policies must address this explicitly.

## 8. Consequences

### Positive consequences

- Normal operations remain local.
- Core functionality does not depend on external storage availability.
- The owner has additional recovery options.
- Backup destinations can be changed without redesigning operational storage.

### Negative consequences

- Additional implementation complexity.
- Encryption key management becomes critical.
- Backup integrity and restoration require testing.
- Retention policies must be carefully designed.

## 9. Implementation status

The hybrid storage strategy has been selected, but it is not yet implemented.

Current state:
- Conversation histories are stored in process memory.
- No persistent database is currently connected.
- No automated backup system exists.
- No external backup destination is configured.
- No backup encryption or restoration workflow has been implemented.

Future implementation should begin with reliable local persistence before introducing external backups.

## 10. Future considerations

Future development should investigate:

- SQLite integration.
- Database migration management.
- Encryption at rest.
- Backup versioning.
- Incremental backups.
- Integrity verification.
- Secure key management.
- Backup retention policies.
- Restoration testing.
- Migration between devices.

## 11. References

- `README.md`
- `SECURITY.md`
- `docs/architecture/overview.md`
- `docs/architecture/system-design.md`
- `docs/architecture/data-flow.md`
