# HAKI intelligence orchestration

## Purpose

The Intelligence Orchestrator coordinates document and evidence analysis after secure intake, extraction and pseudonymisation. A trusted document-ingested event from an authorised HAKI upload workflow starts routine processing automatically. The orchestrator is an event-driven backend service, not an advocate-facing button, and routine analysis does not wait for an advocate to initiate it. It is not an AI agent itself.

## Inputs and privacy boundary

The orchestrator accepts trusted job metadata and task-scoped pseudonymised content. It must not accept or expose the token-to-identity mapping vault. It confirms document and case association, job purpose and allowed processing, case-level service authorisation, successful extraction and required privacy preparation, and relevant source references and processing versions.

If a document is not associated with a case, or required privacy preparation has failed, the orchestrator pauses the job for authorised resolution.

## Agent dependency graph

- Document Intelligence performs classification, extraction and document-level structuring in the trusted processing stage.
- Evidence Analyst creates candidate factual propositions from extracted, pseudonymised content.
- Chronology and Contradiction analyses compare evidence and events across the case.
- Kenyan Legal Research investigates legal issues raised by the evidence and task.
- Adversarial Review challenges the developing analysis and identifies unsupported assumptions.
- Verification Engine and Quality Control run independently of generative agents.

Tasks may execute concurrently only when their inputs and dependencies are satisfied. A failed upstream task must prevent dependent tasks from being presented as complete.

## Job lifecycle

Recommended job states: queued, validating, extracting, privacy_preparation, awaiting_dependencies, processing, verifying, quality_control, completed, completed_with_warnings, failed, awaiting_advocate_review and cancelled.

Persist job state, task dependencies, retry count, timestamps, safe error metadata and versions of relevant prompts, models and processing services.

## Incremental analysis

A new document should create a new ingestion job and a dependency evaluation. The orchestrator should identify affected entities, evidence propositions, timeline events and analysis tasks. It should schedule only necessary downstream work and mark earlier affected findings for reassessment. It must preserve previous versions and avoid duplicate entries.

## Reliability requirements

- Asynchronous jobs for long-running tasks.
- Idempotency keys and duplicate suppression.
- Bounded retries with backoff.
- Explicit timeout and provider-failure handling.
- Dead-letter or manual recovery path for persistent failures.
- No silent fallback to unpseudonymised model inputs.
- Per-case isolation and least-privilege service identities.
- Observability that avoids raw case text and identity mappings.
- Clear partial-completion states.

## Human review

The orchestrator prepares and updates draft intelligence records automatically when authorised documents are uploaded and pass the required checks. It must not approve legal conclusions, resolve factual disputes or submit legal documents. The advocate reviews, corrects, rejects or approves findings through the HAKI workspace. An advocate may request additional targeted analysis, but this is optional follow-up and not the trigger for routine document processing.
