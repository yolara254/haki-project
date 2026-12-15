# HAKI technical roadmap
## Integrated digital justice and privacy-preserving legal intelligence

## 1. Strategic direction

HAKI connects people seeking legal assistance with advocates and equips those advocates with privacy-preserving intelligence for document-intensive legal work.

Its technical development is organised around three connected layers:

1. **Digital Justice Infrastructure** — client access, legal-assistance intake, case management, document handling and advocate workflows.
2. **Legal Intelligence Infrastructure** — document intelligence, evidence analysis, chronology, contradiction analysis, Kenyan legal research and adversarial review.
3. **Trust and Privacy Infrastructure** — identity separation, pseudonymisation, authorisation, case isolation, source traceability, verification and accountability.

The roadmap develops these layers as one integrated platform. The operational platform remains the foundation; intelligence capabilities connect to its existing case records, documents, authentication and security boundaries.

The current status of individual capabilities is maintained in [Platform Status](PLATFORM-STATUS.md).

## 2. Development priorities

The roadmap is organised into connected workstreams. Each workstream produces a defined technical capability and contributes to the wider HAKI architecture.

## Workstream 1 — Digital justice foundation

Strengthen the platform that connects people seeking legal assistance with advocates and authorised administrators.

Development priorities:

- Improve legal-assistance intake and the clarity of information requested from applicants.
- Strengthen case records, timelines, document workflows and case-related communication.
- Improve advocate workflows for reviewing assigned matters and recording case activity.
- Improve administrative case allocation and operational oversight.
- Improve accessibility, reliability and usability across client and advocate journeys.
- Gather structured feedback from people using the service and from advocates.

**Outcome:** a dependable digital environment for requesting, managing and delivering legal assistance.

## Workstream 2 — Evidence and provenance infrastructure

Build the evidence model that makes legal intelligence inspectable and traceable.

Development priorities:

- Map the existing case and document data model and reuse established identifiers.
- Define source-document references, including document versions and page or passage locations.
- Establish an evidence ledger linking candidate factual claims to documentary sources.
- Distinguish source text, extracted facts, inference, advocate annotation and external legal authority.
- Preserve corrections and review history without overwriting original source material.
- Represent unsupported, conflicting and incomplete claims explicitly.
- Maintain traceability from analytical output back to the source record.

**Outcome:** an evidence infrastructure in which every material analytical claim can be examined against its supporting source.

## Workstream 3 — Privacy-preserving document intelligence

Develop document-processing capabilities for authorised advocate workflows.

Development priorities:

- Validate document formats, integrity and processing eligibility.
- Extract text from scanned and digital legal documents.
- Identify candidate entities, dates, events, references and document structures.
- Preserve page- and passage-level source references.
- Detect direct identifiers and assess contextual identification risks.
- Apply task-scoped pseudonymisation and data minimisation.
- Keep original documents intact and available for authorised professional review.
- Surface extraction uncertainty, incomplete processing and failures.

**Outcome:** structured, source-linked case information prepared for secure analytical processing and advocate review.

## Workstream 4 — Evidence Intelligence Engine

Develop the specialist analytical capabilities that help advocates examine case material systematically.

### Document Intelligence

- Classifies selected documents.
- Extracts text and structured information.
- Identifies candidate entities, dates, events and document structure.
- Preserves source references and flags ambiguous extraction.

### Evidence Analysis and Evidence Ledger

- Organises candidate factual claims.
- Links claims to supporting, conflicting or qualifying source material.
- Distinguishes direct source content from inference and interpretation.
- Records missing or insufficient support.

### Chronology and Contradiction Analysis

- Builds source-linked event timelines.
- Identifies potential inconsistencies in dates, sequence, attribution and accounts.
- Presents relevant source passages for comparison.
- Leaves assessment of significance to the advocate.

### Kenyan Legal Research

- Retrieves relevant legislation and judicial authorities from identified legal sources.
- Records citations and relevant passages.
- Distinguishes retrieved legal authority from generated explanation.
- Supports verification against the underlying authority.

### Adversarial Review

- Challenges preliminary analysis.
- Identifies assumptions, evidentiary gaps and alternative interpretations.
- Tests whether conclusions overstate what the sources establish.
- Highlights issues requiring professional judgement.

These capabilities operate as coordinated functions within the Evidence Intelligence Engine. Deterministic software performs checks that do not require language-model reasoning.

**Outcome:** an integrated set of advocate-facing intelligence capabilities for examining documents, evidence, timelines and legal issues.

## Workstream 5 — Verification and quality control

Build independent verification and quality-control services around analytical outputs.

Development priorities:

- Verify quotations against source text.
- Check document, page and passage references.
- Validate dates, chronology ordering and arithmetic where deterministic checks are possible.
- Validate legal citation structure and retrieve cited authorities from identified sources.
- Flag missing citations, unsupported claims and inconsistent source references.
- Distinguish passed checks, failed checks and checks that could not be completed.
- Ensure incomplete analytical jobs are clearly identified and cannot appear as complete reports.
- Preserve verification results and relevant review history.

**Outcome:** visible, testable controls that show advocates what has been checked, what has failed and what remains unresolved.

## Workstream 6 — Secure orchestration and advocate workspace

Connect intelligence capabilities through controlled workflows inside HAKI.

Development priorities:

- Require server-side authorisation before every sensitive analytical task.
- Limit each task to the minimum information and documents required.
- Coordinate processing through an orchestrator with explicit job states and dependencies.
- Isolate case context and prevent cross-case retrieval or information leakage.
- Keep model credentials and privileged secrets server-side.
- Provide clear states for pending, completed, partially completed and failed jobs.
- Present source-linked claims, uncertainty, verification results and unresolved issues in the advocate workspace.
- Enable advocates to correct, reject, annotate and decide whether to use analytical material.
- Record proportionate processing and review events.

**Outcome:** legal intelligence integrated into authorised case workflows, with advocates directing and reviewing the work from within the HAKI environment.

## Workstream 7 — Privacy, security and governance

Apply privacy and security controls across the platform and intelligence workflows.

Development priorities:

- Maintain role-based and case-level authorisation across application and database layers.
- Review authentication, database permissions and row-level security as capabilities are integrated.
- Protect private document storage and controlled document-access workflows.
- Keep identity-to-token mappings separate from pseudonymised processing material.
- Assess prompt injection, contextual re-identification, sensitive logging and cross-case leakage.
- Define retention and deletion controls for extracted text, intermediate outputs, embeddings and reports.
- Establish incident handling, backup and recovery procedures.
- Document data-protection responsibilities and the purpose governing each processing activity.
- Test unauthorised access and denial cases alongside successful workflows.

**Outcome:** privacy, confidentiality and security embedded throughout HAKI's technical and operational design.

## Workstream 8 — Evaluation and advocate-led validation

Evaluate HAKI against the demands of real legal workflows and the needs of people seeking assistance.

Development priorities:

- Use synthetic case files and controlled test scenarios for early development.
- Define task-specific measures for extraction, source attribution, chronology, contradiction analysis and legal research.
- Measure unsupported claims, missed information, false positives, citation errors and failure rates.
- Evaluate performance across document quality, formats and relevant language conditions.
- Involve practising advocates in usability and usefulness assessment.
- Gather feedback from people affected by the legal-assistance process.
- Document findings, errors, corrections and resulting design changes.
- Govern the use of live case information through the applicable legal, ethical, security and institutional requirements.

**Outcome:** an evidence base for system performance, practical usefulness, limitations and safeguards.

## Workstream 9 — Custodial digital access

Develop the controlled kiosk model as an access channel within HAKI's wider digital justice architecture, with a focus on Nairobi Industrial Area Prison.

Development priorities:

- Assess the kiosk model against institutional procedures and operational conditions.
- Evaluate restricted access, device lockdown and session isolation.
- Develop secure document scanning and upload workflows.
- Address confidentiality, physical observation and secure session teardown.
- Assess accessibility, connectivity, maintenance and technical support.
- Coordinate institutional engagement and testing.
- Use findings to guide the design and implementation of a controlled custodial access model.

**Outcome:** a secure custodial access pathway connected to HAKI's legal-assistance workflows.

## 3. Sequenced development phases

The workstreams progress through five connected phases. Privacy, security, advocate participation and evaluation remain active throughout.

| Phase | Technical focus | Key deliverables |
|---|---|---|
| **1. Foundation and integration** | Platform review, workflow mapping, data model and security boundaries | Architecture baseline, integration map, prioritised requirements and threat model |
| **2. Evidence and privacy foundation** | Source references, evidence ledger, document extraction and pseudonymisation | Source-linked evidence model, document-processing workflow and identity-separation controls |
| **3. Intelligence capabilities** | Document intelligence, evidence analysis, chronology, contradiction analysis and Kenyan legal research | Coordinated analytical functions with source references and advocate-facing outputs |
| **4. Verification and orchestration** | Independent checks, quality control, job coordination and advocate review | Integrated intelligence workflow with verification results, error states and review records |
| **5. Evaluation and controlled expansion** | Advocate evaluation, security testing, custodial access development and public documentation | Evaluation findings, strengthened safeguards, documented architecture and reusable public-interest outputs |

Progression between phases is informed by technical results, security review, advocate feedback and evaluation findings. The phases are sequenced to establish the evidence and privacy foundations before expanding analytical complexity.

## 4. Technical integration principles

Every intelligence capability integrates with the existing HAKI platform through controlled interfaces.

- Preserve the existing application, database, authentication model, roles, row-level security and private document storage.
- Reuse existing case and document identifiers wherever appropriate.
- Keep original case records and documents authoritative.
- Make changes additive and backward-compatible.
- Enforce authorisation at the server and data layers.
- Keep case context isolated across analytical tasks.
- Keep model credentials and privileged service keys server-side.
- Separate identity mappings from pseudonymised processing material.
- Preserve source references throughout extraction and analysis.
- Make errors, partial processing and failed verification visible.
- Record material processing and review events.
- Maintain rollback and recovery capability for platform changes.

## 5. Evaluation framework

Evaluation examines each capability against its intended legal workflow.

| Capability | Evaluation focus |
|---|---|
| Document reading and OCR | Extraction fidelity, completeness and performance across document quality and formats |
| Identifier detection and pseudonymisation | Identifier detection, replacement accuracy, token consistency and contextual identification risk |
| Evidence analysis | Claim accuracy, source attribution, unsupported assertions and treatment of conflicting material |
| Chronology analysis | Date extraction, event ordering and source traceability |
| Contradiction analysis | Relevant inconsistency detection, false positives and quality of supporting passages |
| Kenyan legal research | Authority relevance, citation accuracy, source retrieval and quotation fidelity |
| Verification and quality control | Detection of errors, missing sources, failed checks and incomplete outputs |
| Advocate workspace | Usability, review time, correction patterns and professional usefulness |
| Security and privacy | Access control, case isolation, information leakage, retention and deletion behaviour |

Evaluation uses controlled synthetic material during early development. Advocate-led assessment examines whether outputs are understandable, verifiable and useful within actual legal workflows.

## 6. Public-interest technical outputs

HAKI's technical development produces reusable knowledge and infrastructure for the wider digital justice field.

Public-interest outputs include:

- A documented reference architecture for privacy-preserving legal intelligence.
- An evidence-ledger specification and source-provenance model.
- Document-processing and pseudonymisation design patterns.
- Evaluation methods and synthetic legal case test material.
- Technical documentation on verification, case isolation and advocate review.
- Research on the opportunities and risks of AI in legal workflows.
- Reusable software components where release is safe, lawful and appropriately licensed.

The public repository documents HAKI's architecture, methods and development. The production application and sensitive operational information remain governed separately. Software components are released deliberately, with appropriate security, privacy and licensing review.

## 7. Delivery and governance

The roadmap is delivered through coordinated technical and professional oversight.

- **YOLARA** provides organisational direction and governance of HAKI's public-interest purpose.
- **Advocates** guide legal workflows, assess analytical usefulness and retain professional responsibility for legal work.
- **Technical development** maintains application integrity, integration quality, privacy controls and system reliability.
- **Security and privacy oversight** reviews access, data handling, retention, incident response and changes to processing.
- **Evaluation** informs improvements through structured testing, advocate feedback and documented findings.

The roadmap is a living technical plan. Priorities are refined as implementation progresses, new evidence emerges and the needs of people using HAKI become clearer.

## 8. Related documentation

- [HAKI Reference Architecture](HAKI-REFERENCE-ARCHITECTURE.md)
- [Privacy-Preserving AI](PRIVACY-PRESERVING-AI.md)
- [Responsible AI Principles](RESPONSIBLE-AI-PRINCIPLES.md)
- [Platform Status](PLATFORM-STATUS.md)
