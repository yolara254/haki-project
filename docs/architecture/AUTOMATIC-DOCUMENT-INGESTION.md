# HAKI advocate-led document processing and GPT-assisted case analysis

## Purpose

HAKI connects digital access to legal assistance with secure document handling and advocate-led legal intelligence. Original case documents remain unchanged and authoritative. An advocate reviews the matter before authorising detailed AI-assisted analysis.

## Common intake and document preparation

1. A person submits a legal-assistance request and documents through HAKI.
2. HAKI stores original files securely and preserves their case and document references.
3. An advocate reviews the request and original documents and authorises detailed processing.
4. Document-processing services extract digital text and OCR scanned pages. These services make content machine-readable; they do not perform legal analysis.
5. Page- and passage-level source references, extraction status and review history are retained.
6. A privacy pipeline identifies direct identifiers and contextual disclosure risks and applies case-scoped pseudonymisation.
7. HAKI validates the prepared material and presents it to the advocate for review and explicit approval.
8. External AI processing remains blocked until validation and advocate approval are complete.

## GPT-powered analysis

After approval, one GPT-powered Legal Intelligence Engine performs five specialised analytical functions through coordinated tasks:

1. **Document Intelligence** — classifies documents, identifies purpose and structure, organises extracted information and locates passages.
2. **Evidence Analysis** — identifies candidate propositions and supporting or contradicting evidence.
3. **Chronology and Contradiction Analysis** — builds source-linked timelines and identifies inconsistencies and unresolved differences.
4. **Kenyan Legal Research** — researches legislation and judicial authorities using traceable legal sources.
5. **Adversarial Review** — tests arguments, identifies unsupported assertions and alternative interpretations.

The AI Intelligence Orchestrator coordinates task dependencies and structured outputs. Independent Verification and Quality Control check sources, citations, completeness and unresolved failures. These are control processes, not additional AI agents.

## Identity reconstruction and advocate presentation

The GPT engine receives approved pseudonymised text and controlled source references. It does not receive original identifiable files or access to the identity-mapping vault.

After analysis and verification, a separate permission-controlled server-side service reconstructs identities for the authorised advocate view. The Evidence Ledger presents real names and identities, source references, uncertainty and limitations. Advocates do not manually decode tokens.

## Additional documents

New uploads enter the same secure document-intake and extraction workflow. HAKI associates each document with the correct matter, preserves its original, records extraction and review status, and identifies affected analysis dependencies. The advocate authorises any subsequent detailed processing and reviews any changed privacy preparation before external AI processing.

## Failure and recovery

Failures in extraction, identifier detection, pseudonymisation, privacy validation, advocate approval, task execution or output verification remain visible. Incomplete work is not presented as completed analysis. Retries are bounded and idempotent. HAKI never falls back to sending unpseudonymised material.

## Acceptance scenarios

Synthetic Kenyan criminal-case files are used to verify:
1. Original documents remain unchanged and correctly associated.
2. Digital text and scanned pages are extracted with source references.
3. Advocate verification or correction is required before text becomes eligible for analysis.
4. Direct and contextual identifiers are detected, and uncertain material is held for review.
5. Pseudonymised content is presented to the advocate for approval.
6. No external analytical processing proceeds without explicit approval.
7. The GPT engine performs the five analytical functions using only approved pseudonymised text.
8. Source references, verification, quality-control outcomes and identity reconstruction are auditable.
9. The advocate receives identity-resolved findings and retains legal responsibility.

These scenarios define validation requirements; they do not imply that the full workflow is already operational.
