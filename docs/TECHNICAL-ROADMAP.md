# HAKI technical roadmap
## Integrated digital justice and legal intelligence infrastructure

## Purpose

HAKI's roadmap brings together two connected objectives: improving access to legal assistance and developing privacy-preserving information infrastructure for the advocates serving people navigating the criminal justice system.

The roadmap is organised around one shared platform with three connected layers:

1. **Digital Justice Infrastructure** — connects people seeking assistance with advocates and supports case management.
2. **Legal Intelligence Infrastructure** — develops evidence-grounded analytical tools for authorised advocates.
3. **Trust and Privacy Infrastructure** — protects confidential information, controls access and supports accountability across both layers.

This is a development roadmap, not a claim that every listed capability is already implemented. The current state of the platform is described separately in [Platform Status](PLATFORM-STATUS.md).

---

## Workstream 1 — Strengthen the digital justice foundation

Continue improving the operational platform that connects people seeking legal assistance with advocates and authorised administrators.

- Improve legal-assistance intake and the clarity of information requested from applicants.
- Strengthen case records, case timelines, document workflows and case-related communication.
- Improve advocate workflows for reviewing assigned matters and recording case activity.
- Improve administrative case allocation and oversight.
- Improve accessibility, reliability and usability across the client and advocate journeys.
- Gather structured feedback from people using the service and from advocates.

**Intended outcome:** a dependable, accessible digital environment for requesting, managing and delivering legal assistance.

## Workstream 2 — Build the evidence foundation

Establish the evidence and provenance model that makes legal intelligence reviewable.

- Audit existing case and document records before proposing schema changes.
- Reuse existing case and document identifiers wherever possible.
- Define a source-document reference model that can identify document versions, pages and passages.
- Design an evidence ledger linking candidate factual claims to their documentary sources.
- Distinguish source text, extracted facts, inference, advocate annotation and external legal authority.
- Preserve corrections and review history without silently overwriting source material.
- Define how unsupported, conflicting and incomplete claims are represented.

**Intended outcome:** an evidence model in which analytical claims can be inspected and traced to the material supporting them.

## Workstream 3 — Develop privacy-preserving document intelligence

Develop task-specific document processing for authorised advocate workflows.

- Validate document formats, integrity and processing eligibility.
- Improve OCR and text extraction for scanned and digital legal documents.
- Identify candidate entities, dates, events, references and document structure.
- Preserve page- and passage-level source references wherever technically possible.
- Assess identifier detection and contextual re-identification risks.
- Apply task-scoped pseudonymisation and data minimisation where appropriate.
- Keep original documents authoritative and available for authorised review.
- Make extraction uncertainty and processing failures visible.

**Intended outcome:** structured, source-linked information that helps advocates review case documents without treating extracted text as a substitute for the originals.

## Workstream 4 — Develop advocate-centred analytical capabilities

Introduce specialised analytical capabilities incrementally, beginning with tasks that can be evaluated against source material.

### Proposed analytical roles

1. **Document Intelligence Agent** — classifies documents and extracts candidate information with source references.
2. **Evidence Analyst Agent** — creates candidate claims and links them to supporting or conflicting source material.
3. **Chronology and Contradiction Agent** — organises events and identifies potential inconsistencies for investigation.
4. **Kenyan Legal Research Agent** — retrieves legislation and judicial authorities from identified legal sources and records verifiable references.
5. **Adversarial Review Agent** — challenges preliminary analysis, identifies gaps and presents alternative interpretations.

The system should use a small number of clearly defined analytical roles. It should not add agents merely to create the appearance of technical sophistication. Deterministic software should handle checks that do not require language-model reasoning.

**Intended outcome:** advocate-facing analytical assistance that helps organise and interrogate case information while preserving uncertainty and source traceability.

## Workstream 5 — Independent verification and quality controls

Build verification and quality controls as distinct services rather than relying solely on a second language model to agree with the first.

- Verify quotations against source text.
- Check document, page and passage references.
- Validate dates, chronology ordering and arithmetic where deterministic checks are possible.
- Validate legal citation structure and retrieve cited authorities from identified sources.
- Flag missing citations, unsupported claims and inconsistent source references.
- Distinguish passed checks, failed checks and checks that could not be completed.
- Prevent incomplete analytical jobs from being presented as complete reports.

**Intended outcome:** visible, testable controls that help advocates understand what has and has not been verified.

## Workstream 6 — Secure orchestration and advocate review

Connect the analytical capabilities through a controlled workflow within the existing HAKI platform.

- Require server-side authorisation before every sensitive analytical task.
- Limit each task to the minimum information and documents required.
- Coordinate processing through an orchestrator with explicit job states and dependencies.
- Isolate case context and prevent cross-case retrieval or information leakage.
- Keep model credentials and privileged secrets server-side.
- Provide clear states for pending, completed, partially completed and failed jobs.
- Present source-linked claims, uncertainty, verification results and unresolved issues in the advocate workspace.
- Allow advocates to correct, reject, annotate and decide whether to use analytical material.
- Record proportionate processing and review events.

**Intended outcome:** an integrated advocate workflow in which legal intelligence is used within authorised case management, not through uncontrolled export to a separate AI product.

## Workstream 7 — Privacy, security and governance

Treat privacy and security as continuous requirements across the platform and intelligence workflows.

- Audit authentication, role design, database permissions and row-level security.
- Confirm storage privacy, signed access patterns and document lifecycle controls.
- Threat-model prompt injection, contextual re-identification, sensitive logging and cross-case leakage.
- Protect identity-to-token mappings separately from pseudonymised material.
- Define retention and deletion rules for extracted text, intermediate outputs, embeddings and reports.
- Establish incident handling, backup and recovery procedures.
- Document data-protection responsibilities and review the lawful basis and purpose for each processing activity.
- Test denial cases and unauthorised access, not only successful workflows.

**Intended outcome:** a defensible privacy and security posture proportionate to the sensitivity of criminal justice information.

## Workstream 8 — Evaluation with advocates and affected communities

Evaluate the platform against real workflow needs without exposing people to unvalidated systems.

- Begin with synthetic case files and controlled test scenarios.
- Define task-specific evaluation measures for extraction, source attribution, chronology, contradiction detection and legal research.
- Measure unsupported claims, missed information, false positives, citation errors and failure rates.
- Evaluate performance across document quality, formats and relevant language conditions.
- Involve practising advocates in usability and usefulness assessment.
- Seek feedback from people affected by the legal-assistance process.
- Document limitations, incidents, corrections and design changes.
- Use live case information only where the required legal, ethical, security and institutional approvals are in place.

**Intended outcome:** evidence about where the system is useful, where it fails and what safeguards are needed before broader use.

## Workstream 9 — Custodial access feasibility

Continue assessing whether HAKI can provide secure digital access to legal assistance in custodial environments, with a focus on Nairobi Industrial Area Prison.

- Assess the proposed kiosk model against institutional procedures.
- Evaluate restricted access, device lockdown and session isolation.
- Assess document scanning, confidentiality and secure session teardown.
- Consider accessibility, connectivity, maintenance and technical support.
- Coordinate any testing with the relevant authorities.
- Use feasibility findings to inform whether a controlled pilot is appropriate.

**Intended outcome:** an evidence-informed decision about custodial access. This workstream remains feasibility and institutional engagement, not an operational prison service or approved prison-wide deployment.

---

## Indicative 12-month development ambition

The following is a proposed Fellowship-period sequence, subject to technical audit, resourcing, partner participation and evaluation findings. It is not a guarantee that every capability will be production-ready within the period.

| Period | Focus | Intended milestone |
|---|---|---|
| Months 1–2 | Architecture, security and workflow audit; advocate and community discovery | Validated baseline, threat model, prioritised requirements and evaluation plan |
| Months 3–4 | Evidence model and ledger prototype | Synthetic-case evidence ledger with source-linked claims |
| Months 5–6 | Document intelligence and privacy preparation | Controlled document-processing prototype with traceability and privacy tests |
| Months 7–8 | Chronology, contradiction and legal research prototypes | Advocate-reviewable analytical workflows with source references |
| Months 9–10 | Verification, adversarial review and orchestration | Integrated prototype with explicit verification and failure states |
| Months 11–12 | Advocate evaluation, security testing and public documentation | Evaluation report, documented reference architecture and reusable outputs where safe and appropriately licensed |

The sequence should be revised based on evidence. Security, privacy and advocate feedback are continuous workstreams, not final-stage checks.

## Intended public-interest outputs

HAKI aims to leave behind more than a working application. Subject to safety review and appropriate licensing, intended public-interest outputs include:

- A documented reference architecture for privacy-preserving legal intelligence.
- An evidence-ledger specification and source-provenance model.
- Reusable evaluation methods and synthetic test cases.
- Technical documentation on verification, case isolation and human review.
- Openly documented lessons about the limits and risks of AI in legal workflows.
- Reusable software components where release is safe, lawful and technically appropriate.

The public repository is a project showcase and documentation space, not the production application codebase. Reusable software release should be explicit; publication of documentation does not imply that production code or sensitive operational details are open source.

## Delivery principles

- Preserve the existing HAKI application; do not rebuild it as a separate product.
- Audit the actual implementation before proposing database or application changes.
- Make changes incrementally and keep them backward-compatible.
- Do not weaken existing access controls or row-level security to enable AI features.
- Use synthetic data for early development and evaluation.
- Do not claim accuracy, impact or readiness without documented evidence.
- Keep advocates responsible for professional judgement and legal decisions.
