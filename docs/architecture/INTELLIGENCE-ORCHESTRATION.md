# HAKI GPT Legal Intelligence Orchestration

## Purpose and status

The AI Intelligence Orchestrator coordinates one GPT-powered Legal Intelligence Engine. The same underlying GPT model performs five specialised analytical functions through separate, controlled tasks. The orchestrator is a trusted backend service; it is not a sixth AI agent and it does not make legal decisions.

The engine and end-to-end workflow are in development and require controlled synthetic testing and validation.

## Advocate-led processing lifecycle

1. A person submits a legal-assistance request and documents through HAKI.
2. Original documents are stored securely and remain unchanged.
3. An advocate reviews the request and original material and authorises detailed processing.
4. HAKI extracts digital text and performs OCR on scanned pages, retaining source references.
5. A server-side privacy pipeline detects identifiers and contextual disclosure risks, then pseudonymises the extracted text.
6. HAKI validates the prepared material and presents it to the advocate.
7. The advocate checks, corrects and explicitly approves the pseudonymised material.
8. If validation or approval is incomplete, external AI processing remains blocked.
9. The GPT Legal Intelligence Engine performs the authorised analytical tasks using only approved pseudonymised text and controlled source references.
10. Independent Verification and Quality Control check outputs and flag unresolved issues.
11. A separate server-side reconstruction service resolves identities for the authorised advocate view.
12. The advocate reviews source-linked, identity-resolved findings and decides what, if anything, to use.

## Five coordinated analytical functions

1. **Document Intelligence:** classify documents, understand structure and organise extracted information.
2. **Evidence Analysis:** identify candidate propositions and supporting or contradicting passages.
3. **Chronology and Contradiction Analysis:** build source-linked timelines and identify unresolved inconsistencies.
4. **Kenyan Legal Research:** research legislation and judicial authorities using traceable legal sources.
5. **Adversarial Review:** challenge unsupported assertions, test alternative interpretations and surface gaps.

The Orchestrator sequences tasks, provides minimum-necessary relevant context, validates structured outputs, preserves source references, records processing versions and handles failures. It schedules dependent tasks only when required upstream outputs are available. It may run independent tasks concurrently where doing so does not compromise context or provenance.

## Privacy and source boundaries

- Original documents remain in HAKI's private storage, unchanged and authoritative.
- OCR and text extraction are document-processing services, not AI agents.
- Direct identifiers and contextual disclosure risks are assessed within the trusted HAKI boundary.
- The advocate reviews and approves pseudonymised material before external AI processing.
- The GPT engine receives approved pseudonymised text and controlled source references only.
- The identity-mapping vault is separately protected and unavailable to the GPT engine and external model provider.
- Identity reconstruction is a separate permission-controlled server-side operation after analysis and verification and before advocate presentation.
- Pseudonymisation reduces exposure but does not guarantee anonymity.

## Verification and quality control

Independent Verification checks deterministic properties where possible:
- Quotations against approved extracted source text.
- Document, page and passage references.
- Dates, chronology ordering and arithmetic.
- Legal citation structure and retrievable source metadata.

Quality Control checks:
- Completeness of required task outputs.
- Missing source links and unsupported propositions.
- Failed or incomplete tasks.
- Unresolved verification findings and uncertainty.
- Consistency of structured outputs across tasks.

A passed reference check does not establish that the underlying allegation is true. Model agreement does not count as independent verification.

## Job lifecycle and reliability

Processing records should preserve task, case, model, prompt and policy versions; safe status metadata; dependencies; timestamps; retry count; token usage and cost where available. Use idempotency, bounded retries, timeout handling, case isolation and explicit partial-completion states. Never retry by sending unpseudonymised content or silently fall back to a less-protected route.

## Human review

The advocate authorises detailed processing and approves privacy preparation before external AI analysis. The advocate reviews, corrects, rejects, annotates and decides how findings are used. The orchestrator does not accept representation, decide legal issues, resolve factual disputes or submit legal documents.
