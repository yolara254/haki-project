# HAKI Evidence Intelligence Engine
## Two-stage, advocate-centred and evidence-grounded legal intelligence

## 1. Purpose

HAKI's Evidence Intelligence Engine is the legal-intelligence layer within the integrated digital justice platform. It helps advocates understand potential matters before representation and conduct deeper evidence-grounded analysis after accepting a matter.

The Engine follows two stages:

- **Stage 1 — Preliminary Case Assessment:** an authorised intake upload starts a privacy-preserving assessment that prepares an evidence-linked brief for the advocate's representation decision.
- **Stage 2 — Full Case Processing:** after accepting representation, the advocate initiates the dedicated **Full Case Processing** control and approves the proposed pseudonymisation before the five specialised analytical agents begin.

Its central principle is:

> Every material analytical claim remains connected to the source material that supports, qualifies or contradicts it.

The Engine operates within HAKI's governed case environment. It is not a public chatbot or an autonomous legal decision-maker.

## 2. Stage 1 — Preliminary Case Assessment

### Case Intake and Assessment Agent

An authorised upload enters secure storage, extraction, OCR, identifier detection, contextual re-identification assessment, task-scoped pseudonymisation and privacy validation.

The Case Intake and Assessment Agent receives only minimum-necessary, privacy-validated pseudonymised content. It prepares a structured brief covering:
- Nature of the matter and apparent legal-assistance need.
- Parties, allegations, charges, claims and issues recorded in the documents.
- Procedural history and important dates.
- Urgent issues, including custody and upcoming court events.
- Missing documents and information.
- Inconsistencies and questions requiring clarification.
- Source references for every factual statement.
- Extraction limitations, uncertainty and unresolved matters.

The agent distinguishes source-recorded facts, allegations, client-reported information, inference and unresolved questions. It does not decide whether representation is accepted or determine guilt, innocence, bail, liberty or legal rights.

Source checks run before a separate server-side reconstruction service resolves identities. The authorised advocate receives the preliminary brief with real names and identities, not pseudonyms, and records whether to accept representation, request information, decline or refer the matter.

Urgent issues are surfaced immediately and do not wait for the representation decision.

## 3. Stage 2 — Full Case Processing

After accepting representation, the advocate initiates full analysis through the dedicated **Full Case Processing** control in the advocate workspace.

HAKI prepares case-scoped pseudonymisation and contextual risk checks, then presents a privacy review. The advocate checks and approves or corrects the proposed pseudonymisation. External analytical processing remains blocked until the required approval is recorded.

The five specialised agents then analyse approved, task-scoped pseudonymised material.

### 3.1 Document Intelligence Agent

Classifies documents, structures extracted information, assesses extraction quality, preserves page and passage references, and flags unreadable or missing content.

### 3.2 Evidence Analyst Agent

Identifies candidate factual propositions, distinguishes allegations and observations from inference, and links each proposition to supporting and contradicting source passages.

### 3.3 Chronology and Contradiction Agent

Builds source-linked timelines, compares accounts and records potential inconsistencies without silently resolving them.

### 3.4 Kenyan Legal Research Agent

Identifies legal issues and retrieves traceable Kenyan legislation and judicial authorities. It distinguishes verified source material from research leads requiring professional confirmation.

### 3.5 Adversarial Review Agent

Challenges unsupported assertions, identifies alternative interpretations, examines gaps in reasoning and surfaces evidential or legal weaknesses.

## 4. Shared orchestration and verification services

### Intelligence Orchestrator

The orchestrator manages stage-specific triggers, task dependencies, case association, permissions, minimum-necessary context, asynchronous execution, retries, recovery and processing history.

It starts Stage 1 after an authorised intake upload passes privacy preparation. It starts Stage 2 only after representation acceptance, advocate initiation through **Full Case Processing**, and approval of the privacy review.

### Verification Engine

The Verification Engine performs deterministic checks where available:
- Compares quotations with source text.
- Confirms document, page and passage references.
- Validates dates, ordering and arithmetic.
- Checks legal citation structure and source retrieval.
- Identifies unsupported claims and missing references.

A check is recorded as passed, failed or not completed. Agreement from another language model is not independent verification.

### Quality Control Engine

The Quality Control Engine checks task completeness, required dependencies, source references, missing citations, unresolved verification failures, partial extraction and incomplete processing. Incomplete or failed work remains clearly identified.

## 5. Identity reconstruction and advocate presentation

Both stages use pseudonymised content for external AI processing. The identity mapping remains in a separately protected vault unavailable to agents and external model providers.

- **Stage 1:** source checks finish, then the server-side reconstruction service resolves identities before the preliminary brief reaches the advocate.
- **Stage 2:** agent analysis, verification and quality control finish, then the reconstruction service resolves identities before findings reach the advocate-facing Evidence Ledger and workspace.

**Pseudonyms are an internal privacy control. Advocates work with real names and identities, not pseudonym-only reports.**

The reconstruction service confirms case assignment, role permissions and purpose; resolves only required tokens; records each reconstruction event; and returns identity-resolved information only to the authorised HAKI workflow. Unresolved tokens are flagged for review.

## 6. Evidence Ledger

The Evidence Ledger is the persistent, source-linked record for both stages.

The Preliminary Evidence View supports the representation decision with uploaded documents, extracted information, allegations, procedural events, initial propositions, urgency flags, missing information and source references.

The Full Case Evidence Ledger adds supporting and contradicting material, chronology, legal research, adversarial observations, verification results, evidential gaps and advocate annotations.

Every entry preserves source document, version, page or passage, processing history, uncertainty, verification state and advocate review history. Internal processing records retain case-scoped tokens; advocates receive identity-resolved findings.

A source-reference check does not establish that an allegation is true or a proposition is judicially established.

## 7. Information and trust boundaries

| Information class | Role in the workflow |
|---|---|
| Original case documents | Authoritative source material, retained in private HAKI storage |
| Extracted text and OCR output | Searchable representation of source documents |
| Pseudonymised processing material | Task-specific content used by AI agents |
| Identity mapping | Separately protected relationship between tokens and actual identities |
| Preliminary case brief | Identity-resolved, source-linked assessment for representation review |
| Evidence records | Source-linked propositions and provenance |
| Analytical outputs | Draft findings, timelines, legal research and adversarial review |
| Verification and audit records | Checks performed, task state and significant actions |
| Advocate-facing ledger | Identity-resolved information for authorised professional review |

Controls include server- and data-layer authorisation, case isolation, privacy validation before external model processing, no identity mapping in model inputs, server-side credentials, private document storage, restricted logging, prompt-injection protection, retention/deletion controls and auditable identity reconstruction.

## 8. Failure handling

The Engine exposes clear states for intake, association, extraction, privacy preparation, privacy review, preliminary assessment, representation decision, full processing, verification, quality control, identity reconstruction, completion with warnings and failure.

A failed privacy check blocks external AI processing. A failed upstream task prevents dependent tasks from being presented as complete. No silent fallback to unpseudonymised external model inputs is permitted.

## 9. Evaluation

Both stages are evaluated with synthetic case material before reliance in legal workflows.

| Capability | Evaluation focus |
|---|---|
| Intake and assessment | Source fidelity, coverage, urgency flags, missing information and unsupported assertions |
| OCR and extraction | Extraction fidelity, OCR performance and page/passage accuracy |
| Pseudonymisation | Identifier detection, token consistency and contextual re-identification risk |
| Evidence analysis | Claim accuracy, source attribution and treatment of conflicting evidence |
| Chronology | Date extraction, event ordering and source traceability |
| Contradiction analysis | Relevant inconsistency detection and false positives |
| Kenyan legal research | Authority relevance, citation accuracy and source retrieval |
| Adversarial review | Assumptions, alternative interpretations and unsupported conclusions |
| Verification and quality control | Detection of source errors, missing references and incomplete tasks |
| Identity reconstruction | Correct mapping, access control and auditability |
| Advocate interface | Usability, correction patterns and professional usefulness |

## 10. Professional boundaries

The Engine supports authorised legal professionals. It does not independently determine guilt, innocence, criminal responsibility, arrest, detention, release, bail, sentencing, entitlement to representation or other matters affecting liberty and legal rights.

Advocates remain responsible for examining sources, applying legal judgement and deciding whether and how analytical material is used. Original documents and authoritative legal sources remain the basis for professional assessment.

## 11. Related documentation

- [HAKI Reference Architecture](../HAKI-REFERENCE-ARCHITECTURE.md)
- [Automatic Document Ingestion](../architecture/AUTOMATIC-DOCUMENT-INGESTION.md)
- [Intelligence Orchestration](../architecture/INTELLIGENCE-ORCHESTRATION.md)
- [Agent Specifications](../agents/AGENT-SPECIFICATIONS.md)
- [Privacy-Preserving AI](../PRIVACY-PRESERVING-AI.md)
- [Evidence Ledger](../evidence-ledger/EVIDENCE-LEDGER.md)
- [Technical Roadmap](../TECHNICAL-ROADMAP.md)
- [Platform Status](../PLATFORM-STATUS.md)
