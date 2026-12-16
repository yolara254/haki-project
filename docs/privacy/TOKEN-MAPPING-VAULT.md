# HAKI token mapping vault

## Purpose

The token mapping vault stores the protected relationship between original identities and pseudonyms used in task-scoped AI processing. It is a separate trust boundary. It is unavailable to the GPT Legal Intelligence Engine, ordinary model prompts, general case-analysis queries and public repository artefacts.

## Design requirements

- Store mappings separately from extracted text, GPT outputs and Evidence Ledger entries.
- Use opaque, non-semantic, collision-resistant tokens scoped to a case and approved processing purpose.
- Protect values with encryption at rest and in transit, with managed key access.
- Enforce server-side authorisation and least-privilege service identities.
- Restrict read operations to explicit, audited reconstruction purposes.
- Prevent broad listing, bulk export and unrestricted search of mappings.
- Exclude original values from logs, telemetry, error messages and analytics.
- Define retention, deletion, backup and key-rotation procedures.
- Preserve mapping version references sufficient to interpret historical analytical outputs without broad vault access.

## Logical mapping record

A logical record contains a mapping-record identifier, case scope and processing purpose, opaque token, protected original value or secure reference, entity type, source document and passage reference, creation/expiry metadata, policy version and authorised reconstruction policy.

The final schema follows an audit of HAKI's actual database and storage architecture. This document specifies the trust boundary and does not prescribe an unreviewed production table.

## Access model

The orchestrator and GPT analytical tasks receive no mapping-vault access. An authorised reconstruction service resolves only the tokens required for a specific workflow after checking case assignment, role and purpose.

Stage 1 reconstruction occurs after preliminary source checks and before the identity-resolved case brief reaches the advocate.

Stage 2 reconstruction occurs after agent analysis, verification and quality control and before findings reach the advocate-facing Evidence Ledger and workspace.

Administrative access follows separate governance and audit controls.

## Audit events

Record who or which authorised service requested access, case scope, purpose, timestamp, outcome and relevant record references. Original identity values are excluded from audit events.

## Failure behaviour

If vault access is unavailable, pseudonymised processing continues only where identity resolution is not required and the task remains safe. Advocate presentation requiring identity resolution fails closed. No agent or frontend component bypasses the vault boundary.
