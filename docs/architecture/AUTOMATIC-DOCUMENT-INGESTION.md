# Automatic document ingestion

## Purpose

HAKI's document-intelligence workflow is triggered by an authorised document upload, not by an advocate manually uploading or initiating routine analysis. A client may submit documents during an initial legal-assistance request or add documents to an existing matter. Authorised staff and, subject to institutional approval, a custodial kiosk may also submit documents through existing HAKI workflows.

This is an intended architecture. It must be mapped to the actual upload endpoints, storage bucket, database records and permissions before implementation.

## Event-driven lifecycle

1. **Upload accepted:** the existing HAKI upload workflow validates and stores the original document in private storage.
2. **Document registered:** the existing document record is linked to the client, intake request or case where known.
3. **Event emitted:** a trusted server-side event records the document identifier, storage reference, uploader, timestamp and association context. Avoid placing raw text or personal data in event payloads.
4. **Idempotent job created:** the ingestion service ensures the same upload event cannot create duplicate processing runs or duplicate evidence entries.
5. **Association checked:** if the case/request relationship is unresolved, place the document in a restricted pending-association queue. Do not guess the case.
6. **File checks:** validate file integrity, permitted type, size, security scan status where available and extraction support.
7. **Trusted extraction:** extract digital text and run OCR for scanned pages only through configured, approved services. Preserve page and passage coordinates where available.
8. **Identifier detection:** identify direct identifiers and contextual re-identification risks within the trusted boundary.
9. **Pseudonymisation:** prepare task-scoped pseudonymised content and store mappings separately.
10. **Agent jobs queued:** trigger downstream analytical work using only the minimum necessary pseudonymised material.
11. **Ledger updated:** persist source-linked draft findings, status, warnings and version history.
12. **Advocate notified:** make results and outstanding issues visible in the authorised case workspace.

## Additional-document behaviour

When a new document arrives for an existing case, the system should process the new document once, compare extracted entities and propositions with existing case material, identify affected timeline events/evidence relationships/contradictions/legal issues, and re-run only dependent analysis tasks. Prior affected findings should be marked for reassessment. Previous outputs must remain versioned and traceable.

## Failure and recovery

Possible states include received, validating, awaiting association, extraction queued, extracting, privacy preparation, awaiting agent processing, processing, completed, completed with warnings, failed and awaiting review.

Failures must retain safe diagnostic metadata without exposing sensitive content in logs. Retries must be idempotent. If extraction, identifier detection or required pseudonymisation fails, external model processing must not proceed by bypassing the privacy boundary.

## Acceptance scenario

Using synthetic documents:
1. A client submits a request with three documents.
2. All three are registered and securely stored.
3. Processing begins without an advocate pressing an analysis control.
4. Extraction, identifier detection and pseudonymisation run.
5. The five agent roles receive appropriate task-scoped inputs.
6. The Evidence Ledger is populated with source references and visible status.
7. Verification and quality control run.
8. The advocate sees draft results in the assigned case workspace.
9. A fourth document is uploaded.
10. Only affected downstream analysis is refreshed; prior findings remain versioned and traceable.

The scenario must be tested end-to-end before the feature is described as operational.
