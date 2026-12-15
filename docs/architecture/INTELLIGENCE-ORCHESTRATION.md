# HAKI intelligence orchestration

## Purpose

The Intelligence Orchestrator coordinates two distinct stages of legal-document intelligence. It is a trusted backend service, not an AI agent and not an advocate-facing analysis button.

- **Stage 1** runs preliminary case assessment after an authorised intake upload passes secure intake and privacy preparation.
- **Stage 2** runs full case intelligence only after an advocate accepts representation, initiates the dedicated **Full Case Processing** control and approves the case-scoped pseudonymisation review.

An upload starts preliminary assessment. It does not automatically start the five-agent full case analysis.

## Common trusted inputs and privacy boundary

The orchestrator accepts trusted job metadata and task-scoped pseudonymised content. It never accepts or exposes the token-to-identity mapping vault.

Before scheduling external AI work, it confirms:
- Document and case/intake association.
- Job purpose and allowed processing.
- Case-level service authorisation.
- Successful extraction and OCR status.
- Identifier detection and contextual risk assessment.
- Required privacy validation.
- Relevant source references and processing versions.

Unresolved associations and failed privacy preparation pause downstream processing for authorised resolution.

## Stage 1 dependency graph: preliminary assessment

1. Secure upload, storage, extraction and OCR.
2. Identifier detection, contextual risk assessment and task-scoped pseudonymisation.
3. Privacy validation and release of minimum-necessary approved content.
4. Case Intake and Assessment Agent prepares the preliminary case brief.
5. Deterministic source-reference and output checks.
6. Server-side identity reconstruction resolves tokens for the authorised advocate view.
7. Advocate reviews the brief and records the representation decision.

The preliminary agent does not decide whether representation is accepted and does not activate the five full-analysis agents.

## Representation gate

The advocate's acceptance of representation is recorded as a case event. The dedicated **Full Case Processing** control becomes available for the represented matter, subject to permissions and applicable safeguards.

Declining, referring or requesting further information does not activate full case analysis. Urgent issues identified during Stage 1 are surfaced immediately.

## Stage 2 dependency graph: full case intelligence

1. Advocate selects **Full Case Processing**.
2. HAKI prepares case-wide, task-scoped pseudonymisation and contextual risk checks.
3. HAKI presents the privacy review to the advocate.
4. Advocate approves or corrects the proposed pseudonymisation.
5. Orchestrator releases approved task-scoped pseudonymised content to the five specialised agents.
6. Agent outputs enter the Evidence Ledger as draft, source-linked records.
7. Verification Engine performs deterministic checks.
8. Quality Control Engine checks completeness and unresolved failures.
9. Server-side identity reconstruction resolves tokens for the authorised advocate view.
10. Identity-resolved findings appear in the Evidence Ledger and advocate workspace.

A failed privacy review blocks external analytical processing. A failed upstream task prevents dependent tasks from being labelled complete.

## Five-agent coordination

- **Document Intelligence Agent:** document-level classification, structure and extraction assessment.
- **Evidence Analyst Agent:** candidate factual propositions and supporting or contradicting source passages.
- **Chronology and Contradiction Agent:** source-linked timeline and inconsistency analysis.
- **Kenyan Legal Research Agent:** traceable legal research and potentially relevant authorities.
- **Adversarial Review Agent:** challenges unsupported assertions and surfaces alternative interpretations and gaps.

Agents exchange structured outputs through the orchestrator. They do not query unrestricted case tables or each other's private context. They never access the identity-mapping vault.

Tasks run concurrently only when their inputs and dependencies are satisfied. The orchestrator supplies minimum-necessary information and records source references, uncertainty and limitations.

## Identity reconstruction boundary

Identity reconstruction is a separate server-side service, not an agent capability.

For Stage 1, it resolves tokens after preliminary output checks and before the brief reaches the authorised advocate.

For Stage 2, it resolves tokens after analysis, verification and quality control and before findings reach the advocate-facing Evidence Ledger and workspace.

The service confirms advocate assignment, case-level permissions and purpose; resolves only required tokens; records each reconstruction event; and returns real names and identities only to the authorised HAKI workflow. Agents and external model providers never receive the mapping vault. An unresolved token is flagged for review and is not silently presented as an identified person.

## Job lifecycle

Stage-specific states include queued, validating, extracting, privacy_preparation, privacy_validation, preliminary_assessment, awaiting_representation_decision, full_processing_ready, awaiting_advocate_privacy_approval, processing, verifying, quality_control, identity_reconstruction, completed, completed_with_warnings, failed, awaiting_review and cancelled.

Persist job state, task dependencies, retry count, timestamps, safe error metadata and relevant prompt, model and processing versions.

## Incremental analysis

New documents enter common intake and privacy preparation. HAKI associates each document with the correct matter and evaluates affected evidence entries, entities, timeline events and analysis dependencies.

For a represented case, the advocate initiates full or targeted reprocessing. The orchestrator checks whether existing privacy approval covers the new material and processing purpose. Changed privacy risks trigger renewed review. Only affected downstream tasks are scheduled; prior findings remain versioned and traceable.

## Reliability requirements

- Asynchronous jobs for long-running tasks.
- Idempotency keys and duplicate suppression.
- Bounded retries with backoff.
- Explicit timeout and provider-failure handling.
- Dead-letter or authorised recovery path for persistent failures.
- No fallback to unpseudonymised external model inputs.
- Per-case isolation and least-privilege service identities.
- Observability without raw case text or identity mappings.
- Explicit partial-completion states.
- Auditable advocate actions for representation, processing initiation and privacy approval.

## Human review

The Case Intake and Assessment Agent prepares information for the representation decision; it does not make that decision.

The advocate explicitly starts Stage 2 through **Full Case Processing** and approves the privacy preparation before external analytical processing. The orchestrator does not approve legal conclusions, resolve factual disputes or submit legal documents. Advocates review, correct, reject, annotate and decide how findings are used.
