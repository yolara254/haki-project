# HAKI technical roadmap
## Integrated digital justice infrastructure

## Purpose

HAKI's roadmap centres on making legal assistance more reachable for people navigating the criminal justice system, including people in custody, while strengthening the capacity of advocates to work with complex case information.

The roadmap has three connected delivery areas:

1. **Digital access to legal assistance** — the online service and shared case-management platform through which people seek assistance and advocates manage matters.
2. **Custodial access through kiosks** — YOLARA's feasibility work to extend the same HAKI legal-assistance service into prisons and correctional facilities, beginning at Nairobi Industrial Area Remand Prison.
3. **Advocate legal intelligence** — a two-stage, evidence-grounded AI workflow that helps advocates understand potential matters and analyse accepted cases.

Privacy, security, accessibility, institutional engagement and human accountability apply across all three areas. Current implementation maturity is recorded in [Platform Status](PLATFORM-STATUS.md).

## Workstream 1 — Digital access to legal assistance

Continue improving the operational platform connecting people seeking legal assistance with advocates and authorised administrators.

- Improve legal-assistance intake and clarity of applicant information.
- Strengthen case records, timelines, document workflows and case-related communication.
- Improve advocate workflows for reviewing assigned matters and recording case activity.
- Improve administrative case allocation and oversight.
- Improve accessibility, reliability and usability across client and advocate journeys.
- Gather structured feedback from people using the service and from advocates.
- Identify barriers that prevent people from completing intake or remaining connected to legal assistance.

**Intended outcome:** a dependable digital environment for requesting, managing and delivering legal assistance.

## Workstream 2 — Custodial kiosk access

YOLARA has started exploring how HAKI kiosks extend the same digital legal-assistance service into prisons and correctional facilities. Feasibility testing has started at **Nairobi Industrial Area Remand Prison**.

### Kiosk access and user journey
- Define an institutionally acceptable process for authorised kiosk access.
- Design a simple touchscreen journey for requesting legal assistance and submitting permitted information.
- Define secure retrieval of an existing matter without exposing another person's information.
- Define document-scanning workflows and safeguards against misfiling.
- Agree identity-verification, supervision, confidentiality and communication procedures with relevant authorities.
- Establish an accessible process for users requiring interface assistance.

### Device and security architecture
- Validate the Windows 11 Pro locked-down kiosk configuration.
- Restrict browser access to the intended HAKI service and disable unrelated functions.
- Validate touchscreen and kiosk hardware.
- Assess the Epson WorkForce DS-530 II scanner target and local .NET 8 Windows Scanner Bridge design.
- Test session isolation, inactivity warning and termination, sign-out, storage cleanup and secure return to the entry screen.
- Assess network reliability, power protection, device maintenance and technical support.
- Test confidentiality in the physical environment, including screen visibility and document handling.

### Institutional and operational readiness
- Map institutional rules and approval requirements.
- Define responsibilities for access administration, device supervision, support and incident escalation.
- Agree the permitted user journey and boundaries of use.
- Conduct controlled testing to identify operational, technical and confidentiality risks.
- Document feasibility findings and the requirements for any subsequent pilot.

**Current position:** feasibility testing and institutional engagement. This is not an operational prison service or approved prison-wide deployment.

## Workstream 3 — Shared case, document and evidence foundation

Establish the evidence and provenance model connecting legal intelligence to the existing HAKI case-management system.

- Audit existing case and document records before schema changes.
- Reuse existing case and document identifiers.
- Define a source-document reference model for document versions, pages and passages.
- Maintain a source-linked Evidence Ledger.
- Distinguish source text, extracted information, allegations, inference, advocate annotation and external legal authority.
- Preserve corrections and review history without changing original source material.
- Represent unsupported, conflicting and incomplete claims explicitly.
- Maintain identity-resolved advocate views while keeping internal processing tokens separate.

**Intended outcome:** an evidence model in which every analytical claim is inspectable and traceable to its sources.

## Workstream 4 — Stage 1: Preliminary Case Assessment

Build the automated preliminary assessment that starts after an authorised intake upload passes trusted intake and privacy preparation.

### Shared secure intake
- Validate document formats, integrity and processing eligibility.
- Extract digital text and perform OCR on scanned documents through approved services.
- Preserve page- and passage-level source references.
- Detect direct identifiers and contextual re-identification risks.
- Apply task-scoped pseudonymisation.
- Validate token consistency, privacy risk and preservation of evidential meaning.
- Keep original documents unchanged and authoritative.
- Block external AI processing when privacy checks fail.

### Case Intake and Assessment Agent
- Summarise the nature of the matter and apparent legal-assistance need.
- Identify parties, allegations, charges, claims and issues in the source material.
- Extract procedural history and important dates.
- Identify urgent issues, including custody and upcoming court events.
- Identify missing documents, information and clarification questions.
- Link every factual statement to the uploaded document and page or passage.
- Distinguish source-recorded facts, allegations, client-reported information, inference and unresolved questions.

### Advocate representation decision
- Run source checks on the preliminary brief.
- Reconstruct identities through the protected server-side service before advocate presentation.
- Present actual names and identities in the advocate workspace.
- Record accept, request-information, decline or referral decisions.
- Surface urgent issues immediately, independently of the representation decision.
- Apply YOLARA's approved retention, deletion and referral procedures to declined or referred matters.

**Intended outcome:** an accurate, source-linked and identity-resolved preliminary brief that helps an advocate make an informed representation decision.

## Workstream 5 — Stage 2: Full Case Processing

Build the advocate-initiated full analysis workflow for accepted matters.

### Advocate control and privacy review
- Record acceptance of representation.
- Provide a dedicated **Full Case Processing** control in the advocate workspace.
- Prepare case-scoped pseudonymisation and contextual re-identification assessment.
- Check token consistency across relevant documents and relationships.
- Preserve evidential meaning while limiting identity exposure.
- Present the pseudonymisation review to the advocate.
- Record approval or correction before external analytical processing.
- Re-run affected privacy checks after corrections.

### Five specialised agents
1. **Document Intelligence Agent** — classifies documents and structures extracted information with source references.
2. **Evidence Analyst Agent** — creates candidate propositions and links them to supporting or contradicting material.
3. **Chronology and Contradiction Agent** — organises events and identifies inconsistencies for investigation.
4. **Kenyan Legal Research Agent** — retrieves legislation and judicial authorities from identified legal sources and records verifiable references.
5. **Adversarial Review Agent** — challenges preliminary analysis, identifies gaps and presents alternative interpretations.

The Intelligence Orchestrator manages dependencies, minimum-necessary context, asynchronous jobs, case isolation and recovery. Agents receive only approved task-scoped pseudonymised content and never access the identity-mapping vault.

### Verification, quality control and identity reconstruction
- Verify quotations against source text.
- Check document, page and passage references.
- Validate dates, chronology ordering and arithmetic where deterministic checks are possible.
- Validate legal citation structure and retrieve cited authorities from identified sources.
- Flag missing citations, unsupported claims and inconsistent source references.
- Distinguish passed, failed and incomplete checks.
- Prevent incomplete analysis from appearing complete.
- Reconstruct identities automatically after analysis, verification and quality control.
- Present real names and identities in the advocate-facing Evidence Ledger and workspace.

**Intended outcome:** advocate-facing analytical assistance with source-linked findings, identity-resolved information, visible uncertainty and professional oversight.

## Workstream 6 — Evidence Ledger and advocate review

Develop the Evidence Ledger as the shared provenance record for both stages.

- Maintain a Preliminary Evidence View for representation assessment.
- Maintain a Full Case Evidence Ledger for accepted matters.
- Link every proposition to source documents, versions, pages and passages.
- Preserve supporting and contradicting material.
- Record chronology, legal research, adversarial review and verification results.
- Retain internal pseudonymous tokens while presenting identity-resolved information to authorised advocates.
- Preserve versions, corrections and review history.
- Display incomplete extraction, unresolved contradictions and failed checks.
- Keep internal advocate analysis and legal strategy inaccessible to clients unless explicitly approved for client-facing release.

**Intended outcome:** one traceable evidence environment connecting intake, analysis and professional review.

## Workstream 7 — Privacy, security, accessibility and governance

Treat privacy and security as continuous requirements across digital access, custodial kiosks and advocate intelligence.

- Audit authentication, role design, database permissions and row-level security.
- Confirm private storage, signed access patterns and document lifecycle controls.
- Threat-model prompt injection, contextual re-identification, sensitive logging and cross-case leakage.
- Protect identity-to-token mappings separately from pseudonymised material.
- Define retention and deletion for extracted text, intermediate outputs, embeddings and reports.
- Threat-model shared-device risks, shoulder-surfing, session persistence, unauthorised peripherals and physical access.
- Define incident handling, backup and recovery procedures.
- Document data-protection responsibilities and lawful basis and purpose for each processing activity.
- Test denial cases and unauthorised access alongside successful workflows.
- Assess usability and accessibility with intended users and stakeholders.

**Intended outcome:** a defensible, usable and context-appropriate system across online, custodial and advocate workflows.

## Workstream 8 — Evaluation with advocates and affected communities

Evaluate HAKI against the needs of people seeking legal assistance and the professionals serving them.

- Begin AI evaluation with synthetic case files and controlled test scenarios.
- Define measures for intake completion, usability, document submission, case communication and service accessibility.
- Assess kiosk usability, scanning reliability, session isolation, confidentiality, connectivity and support requirements in controlled conditions.
- Define task-specific measures for preliminary assessment, extraction, source attribution, chronology, contradiction detection and legal research.
- Measure unsupported claims, missed information, false positives, citation errors and failure rates.
- Involve practising advocates in usability and usefulness assessment.
- Seek feedback from people affected by the legal-assistance process and relevant custodial stakeholders.
- Document limitations, incidents, corrections and design changes.
- Use live case information or conduct custodial testing only after the required legal, ethical, security and institutional approvals.

**Intended outcome:** documented evidence about access, usability, kiosk feasibility, AI usefulness, failure modes and required safeguards.

## Indicative 12-month development ambition

| Period | Focus | Intended milestone |
|---|---|---|
| Months 1–2 | User and advocate discovery; platform, kiosk and security audit | Validated access needs, baseline, threat model and prioritised requirements |
| Months 3–4 | Digital access improvements; two-stage intake and representation workflow | Improved intake and Stage 1 synthetic prototype |
| Months 5–6 | Privacy preparation, identity reconstruction and shared evidence model | Tested privacy gate and identity-resolved preliminary brief |
| Months 7–8 | Full Case Processing control and five-agent prototypes | Advocate-approved pseudonymisation and Stage 2 synthetic workflow |
| Months 9–10 | Verification, quality control and kiosk feasibility validation | Advocate-reviewable analysis and documented kiosk findings |
| Months 11–12 | Integrated evaluation across user, kiosk and advocate workflows | Evaluation report, security findings, architecture and next-stage decision |

The sequence is revised based on evidence, resourcing, partner participation, institutional engagement and evaluation findings. Access, privacy, security and stakeholder feedback remain continuous workstreams.

## Intended public-interest outputs

Subject to safety review and appropriate licensing, intended outputs include:
- A documented model connecting digital legal assistance with custodial access.
- Kiosk security and session-management design guidance.
- A reference architecture for integrated digital justice and privacy-preserving legal intelligence.
- A two-stage case-intelligence workflow specification.
- An evidence-ledger and source-provenance model.
- Reusable evaluation methods and synthetic test cases.
- Technical documentation on verification, case isolation and human review.
- Publicly documented lessons about access barriers, custodial technology and the limits and risks of AI in legal workflows.
- Reusable software components where release is safe, lawful and technically appropriate.

The public repository is a project showcase and documentation space, not the production application codebase. Publication of documentation does not imply that production code or sensitive operational details are open source.

## Delivery principles

- Keep access to justice as the organising purpose of HAKI.
- Preserve the existing HAKI application; do not rebuild it as separate products.
- Treat custodial kiosks as a core access workstream.
- Audit the actual implementation before database or application changes.
- Make changes incrementally and keep them backward-compatible.
- Preserve existing access controls and row-level security.
- Use synthetic data for early AI development and evaluation.
- Do not claim accuracy, impact, kiosk operation or institutional approval without documented evidence.
- Keep advocates responsible for professional judgement and legal decisions.
