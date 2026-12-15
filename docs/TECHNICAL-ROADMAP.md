# HAKI technical roadmap
## Integrated digital justice infrastructure

## Purpose

HAKI's roadmap is organised around one central purpose: making legal assistance more reachable for people navigating the criminal justice system, including people in custody, while strengthening the capacity of advocates to work with complex case information.

The roadmap has three connected delivery areas:

1. **Digital access to legal assistance** — the online service and shared case-management platform through which people can seek assistance and advocates can manage matters.
2. **Custodial access through kiosks** — a secure, controlled physical access channel being assessed to connect people in prison to the same HAKI service.
3. **Advocate legal intelligence** — evidence-grounded AI capabilities in development to help authorised advocates organise, analyse, research and verify case information.

Privacy, security, accessibility, institutional engagement and human accountability are cross-cutting requirements across all three areas. This is a development roadmap, not a claim that every listed capability is already implemented. The current state is described separately in [Platform Status](PLATFORM-STATUS.md).

---

## Workstream 1 — Strengthen digital access to legal assistance

Continue improving the operational platform that connects people seeking legal assistance with advocates and authorised administrators.

- Improve legal-assistance intake and the clarity of information requested from applicants.
- Strengthen case records, case timelines, document workflows and case-related communication.
- Improve advocate workflows for reviewing assigned matters and recording case activity.
- Improve administrative case allocation and oversight.
- Improve accessibility, reliability and usability across client and advocate journeys.
- Gather structured feedback from people using the service and from advocates.
- Identify barriers that prevent people from completing an intake or remaining connected to the legal-assistance process.

**Intended outcome:** a dependable, accessible digital environment for requesting, managing and delivering legal assistance.

## Workstream 2 — Develop custodial kiosk access

Assess and develop a controlled kiosk model that can extend HAKI's legal-assistance pathway to people who cannot reasonably rely on personal devices or unrestricted internet access in custody.

The current feasibility focus is Nairobi Industrial Area Prison.

### Kiosk access and user journey
- Define an institutionally acceptable process for authorised access to the kiosk.
- Design a simple touchscreen journey for requesting legal assistance and submitting permitted information.
- Determine how a user can identify or retrieve an existing matter without exposing another person's information.
- Define document-scanning workflows and safeguards against misfiling.
- Agree identity-verification, supervision, confidentiality and communication procedures with the relevant authorities.
- Establish an accessible process for users who need assistance navigating the interface.

### Device and security architecture
- Validate the Windows 11 Pro locked-down kiosk configuration.
- Restrict browser access to the intended HAKI service and disable unrelated functions as appropriate.
- Validate the touchscreen and kiosk hardware configuration.
- Assess the Epson WorkForce DS-530 II scanner target and the local .NET 8 Windows Scanner Bridge design.
- Test session isolation, inactivity warning and termination, sign-out, storage cleanup and secure return to the entry screen.
- Assess network reliability, power protection, device maintenance and technical support.
- Test confidentiality in the physical environment, including screen visibility and document handling.

### Institutional and operational readiness
- Map institutional rules and approval requirements.
- Define responsibilities for access administration, device supervision, support and incident escalation.
- Agree the permitted user journey and boundaries of use.
- Use controlled testing to identify operational, technical and confidentiality risks.
- Use findings to decide whether a limited pilot is appropriate.

**Intended outcome:** a tested, institutionally agreed kiosk model and an evidence-informed decision about a controlled pilot. This workstream is currently at feasibility and institutional-engagement stage; it is not an operational prison service or approved prison-wide deployment.

## Workstream 3 — Build the shared case and evidence foundation

Establish the evidence and provenance model that makes legal intelligence reviewable without creating a parallel case-management system.

- Audit existing case and document records before proposing schema changes.
- Reuse existing case and document identifiers wherever possible.
- Define a source-document reference model that can identify document versions, pages and passages.
- Design an evidence ledger linking candidate factual claims to documentary sources.
- Distinguish source text, extracted facts, inference, advocate annotation and external legal authority.
- Preserve corrections and review history without silently overwriting source material.
- Define how unsupported, conflicting and incomplete claims are represented.

**Intended outcome:** an evidence model in which analytical claims can be inspected and traced to the material supporting them.

## Workstream 4 — Develop privacy-preserving document intelligence

Develop automatic, event-driven document processing for files submitted through authorised HAKI upload workflows. Routine processing should begin from the trusted document-ingested event, not from an advocate manually initiating analysis.

- Validate document formats, integrity and processing eligibility.
- Improve OCR and text extraction for scanned and digital legal documents.
- Identify candidate entities, dates, events, references and document structure.
- Preserve page- and passage-level source references wherever technically possible.
- Assess identifier detection and contextual re-identification risks.
- Apply task-scoped pseudonymisation and data minimisation where appropriate.
- Keep original documents authoritative and available for authorised review.
- Make extraction uncertainty and processing failures visible.

**Intended outcome:** structured, source-linked information that helps advocates review case documents without treating extracted text as a substitute for the originals.

## Workstream 5 — Develop advocate-centred analytical capabilities

Introduce specialised analytical capabilities incrementally, beginning with tasks that can be evaluated against source material.

### Proposed analytical roles

1. **Document Intelligence Agent** — classifies documents and extracts candidate information with source references.
2. **Evidence Analyst Agent** — creates candidate claims and links them to supporting or conflicting source material.
3. **Chronology and Contradiction Agent** — organises events and identifies potential inconsistencies for investigation.
4. **Kenyan Legal Research Agent** — retrieves legislation and judicial authorities from identified legal sources and records verifiable references.
5. **Adversarial Review Agent** — challenges preliminary analysis, identifies gaps and presents alternative interpretations.

The system should use a small number of clearly defined analytical roles. Deterministic software should handle checks that do not require language-model reasoning.

**Intended outcome:** advocate-facing analytical assistance that helps organise and interrogate case information while preserving uncertainty and source traceability.

## Workstream 6 — Independent verification and quality controls

Build verification and quality controls as distinct services rather than relying solely on a second language model to agree with the first.

- Verify quotations against source text.
- Check document, page and passage references.
- Validate dates, chronology ordering and arithmetic where deterministic checks are possible.
- Validate legal citation structure and retrieve cited authorities from identified sources.
- Flag missing citations, unsupported claims and inconsistent source references.
- Distinguish passed checks, failed checks and checks that could not be completed.
- Prevent incomplete analytical jobs from being presented as complete reports.

**Intended outcome:** visible, testable controls that help advocates understand what has and has not been verified.

## Workstream 7 — Secure orchestration and advocate review

Connect analytical capabilities through a controlled workflow within the existing HAKI platform.

- Require server-side authorisation before every sensitive analytical task.
- Limit each task to the minimum information and documents required.
- Start routine ingestion and analysis automatically from authorised document-upload events.
- Coordinate processing through an orchestrator with explicit job states and dependencies; do not require an advocate to trigger the standard pipeline.
- Isolate case context and prevent cross-case retrieval or information leakage.
- Keep model credentials and privileged secrets server-side.
- Provide clear states for pending, completed, partially completed and failed jobs.
- Present source-linked claims, uncertainty, verification results and unresolved issues in the advocate workspace.
- Allow advocates to correct, reject, annotate and decide whether to use analytical material.
- Record proportionate processing and review events.

**Intended outcome:** an integrated advocate workflow in which legal intelligence is used within authorised case management, not through uncontrolled export to a separate AI product.

## Workstream 8 — Privacy, security, accessibility and governance

Treat these as continuous requirements across digital access, custodial kiosks and advocate intelligence.

- Audit authentication, role design, database permissions and row-level security.
- Confirm storage privacy, signed access patterns and document lifecycle controls.
- Threat-model prompt injection, contextual re-identification, sensitive logging and cross-case leakage.
- Protect identity-to-token mappings separately from pseudonymised material.
- Define retention and deletion rules for extracted text, intermediate outputs, embeddings and reports.
- Threat-model shared-device risks, shoulder-surfing, session persistence, unauthorised peripherals and physical access.
- Define incident handling, backup and recovery procedures.
- Document data-protection responsibilities and review the lawful basis and purpose for each processing activity.
- Test denial cases and unauthorised access, not only successful workflows.
- Assess usability and accessibility with intended users and relevant stakeholders.

**Intended outcome:** a defensible, usable and context-appropriate system across online, custodial and advocate workflows.

## Workstream 9 — Evaluation with advocates and affected communities

Evaluate HAKI against the needs of the people seeking legal assistance as well as the professionals serving them.

- Begin AI evaluation with synthetic case files and controlled test scenarios.
- Define measures for intake completion, usability, document submission, case communication and service accessibility.
- Assess kiosk usability, scanning reliability, session isolation, confidentiality, connectivity and support requirements in controlled conditions.
- Define task-specific AI measures for extraction, source attribution, chronology, contradiction detection and legal research.
- Measure unsupported claims, missed information, false positives, citation errors and failure rates.
- Involve practising advocates in usability and usefulness assessment.
- Seek feedback from people affected by the legal-assistance process and, where appropriate, custodial stakeholders.
- Document limitations, incidents, corrections and design changes.
- Use live case information or conduct custodial testing only where the required legal, ethical, security and institutional approvals are in place.

**Intended outcome:** evidence about whether HAKI improves access and usability, whether the kiosk model is viable, where AI is useful, where it fails and what safeguards are needed.

---

## Indicative 12-month development ambition

The following is a proposed sequence, subject to technical audit, resourcing, partner participation, institutional engagement and evaluation findings. It is not a guarantee that every capability will be production-ready within the period.

| Period | Focus | Intended milestone |
|---|---|---|
| Months 1–2 | User and advocate discovery; platform, kiosk and security audit | Validated access needs, baseline, threat model and prioritised requirements |
| Months 3–4 | Digital access improvements; kiosk user journey and institutional requirements | Improved intake workflows and documented kiosk operating model |
| Months 5–6 | Kiosk technical validation; shared evidence model | Controlled kiosk security tests and synthetic-case evidence-ledger prototype |
| Months 7–8 | Document intelligence; kiosk usability and scanning tests where authorised | Document-processing prototype and kiosk feasibility findings |
| Months 9–10 | Chronology, contradiction and legal research prototypes; verification | Advocate-reviewable analytical workflows with source references |
| Months 11–12 | Integrated evaluation across user, kiosk and advocate workflows | Evaluation report, security findings, documented architecture and next-stage decision |

The sequence should be revised based on evidence. Access, privacy, security and stakeholder feedback are continuous workstreams, not final-stage checks.

## Intended public-interest outputs

HAKI aims to leave behind more than a working application. Subject to safety review and appropriate licensing, intended outputs include:

- A documented model for connecting digital legal assistance with custodial access.
- Kiosk security and session-management design guidance.
- A reference architecture for integrated digital justice and privacy-preserving legal intelligence.
- An evidence-ledger specification and source-provenance model.
- Reusable evaluation methods and synthetic test cases.
- Technical documentation on verification, case isolation and human review.
- Openly documented lessons about access barriers, custodial technology and the limits and risks of AI in legal workflows.
- Reusable software components where release is safe, lawful and technically appropriate.

The public repository is a project showcase and documentation space, not the production application codebase. Publication of documentation does not imply that production code or sensitive operational details are open source.

## Delivery principles

- Keep access to justice as the organising purpose of HAKI.
- Preserve the existing HAKI application; do not rebuild it as separate products.
- Treat custodial kiosks as a core access workstream, not a peripheral hardware project.
- Audit the actual implementation before proposing database or application changes.
- Make changes incrementally and keep them backward-compatible.
- Do not weaken existing access controls or row-level security.
- Use synthetic data for early AI development and evaluation.
- Do not claim accuracy, impact, kiosk operation or institutional approval without documented evidence.
- Keep advocates responsible for professional judgement and legal decisions.
