# HAKI token mapping vault

## Purpose

The token mapping vault stores the protected relationship between original identifiers and pseudonyms used in task-scoped analytical content. It is a separate trust boundary. It must never be available to the five analytical agents, ordinary model prompts, general case-analysis queries or public repository artefacts.

## Design requirements

- Store mappings separately from extracted text, agent outputs and Evidence Ledger entries.
- Use opaque, non-semantic, collision-resistant tokens scoped to a case and approved processing purpose.
- Protect values with encryption at rest and in transit, with managed key access.
- Enforce server-side authorisation and least-privilege service identities.
- Restrict read operations to explicit, audited reconstruction purposes.
- Prevent broad listing, bulk export and unrestricted search of mappings.
- Avoid exposing original values in logs, telemetry, error messages or analytics.
- Define retention, deletion, backup and key-rotation procedures.
- Preserve a mapping version or reference sufficient to interpret historical analytical outputs without making the vault broadly accessible.

## Logical mapping record

A logical record may contain a mapping-record identifier, case scope and processing purpose, opaque token, protected original value or secure reference, entity type, source document and passage reference, creation/expiry metadata, policy version and authorised reconstruction policy.

The final schema must be based on an audit of HAKI's actual database and storage architecture. This document does not prescribe an unreviewed production table or imply that a vault is already deployed.

## Access model

The orchestrator and agents do not receive mapping-vault access. An authorised reconstruction service may resolve only the tokens required for a specific advocate action after checking case assignment, role and purpose. Administrative access must be separately governed and audited.

## Audit events

Record who or which authorised service requested access, the case scope, purpose, timestamp, outcome and relevant record references. Do not copy original identity values into the audit event.

## Failure behaviour

If vault access is unavailable, pseudonymised processing may continue only where it does not require identity resolution and the task remains safe. Reconstruction must fail closed. No agent or frontend component may bypass the vault boundary.
