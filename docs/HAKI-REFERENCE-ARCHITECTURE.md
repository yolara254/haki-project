# HAKI reference architecture
## Integrated digital justice infrastructure

## 1. Architectural purpose

HAKI is an integrated digital justice platform built by Young Offenders Legal Aid and Reform Advocacy (YOLARA). It connects people seeking legal assistance with advocates and the tools used to manage and examine case information.

HAKI brings three connected capabilities into one platform:

1. **Digital access to legal assistance** — online registration, legal-assistance requests, document submission, case information and advocate workflows.
2. **Custodial access infrastructure** — YOLARA has started exploring how HAKI kiosks extend the same digital legal-assistance service into prisons and correctional facilities. Feasibility testing has started at Nairobi Industrial Area Remand Prison.
3. **Advocate legal intelligence** — a two-stage Evidence Intelligence Engine that helps advocates understand a potential matter before representation and conduct detailed evidence-grounded analysis after accepting it.

A cross-cutting **Trust and Privacy Infrastructure** protects all three capabilities through identity protection, pseudonymisation, access control, secure processing, auditability and information lifecycle governance.

## 2. Core architectural principles

1. **Access to justice is the purpose.** HAKI reduces practical and financial barriers between people and legal assistance.
2. **One connected platform.** Digital access, custodial access, case management and advocate intelligence operate within one governed HAKI environment.
3. **Two-stage intelligence.** An authorised intake upload starts preliminary case assessment. Full Case Processing starts only after an advocate accepts representation and initiates the dedicated control in the advocate workspace.
4. **Privacy before external model analysis.** Trusted extraction, identifier detection, contextual risk assessment, task-scoped pseudonymisation and privacy validation precede external model processing in both stages. Stage 2 also includes advocate review and approval of the proposed pseudonymisation.
5. **Identity mapping is separate.** The token-to-identity mapping remains in a separately protected vault and is excluded from agent inputs.
6. **Identity-resolved advocate experience.** Pseudonyms are an internal AI-processing protection. Both preliminary briefs and full case findings undergo controlled server-side identity reconstruction before advocate presentation.
7. **Evidence before inference.** Analytical claims remain traceable to source documents, pages and passages.
8. **Originals remain authoritative.** AI-derived text and analysis never replace the original document.
9. **Least privilege.** Every user, service and agent receives only the access required for its authorised role, case and task.
10. **Fail safely.** Failed extraction, privacy validation, agent execution or verification remains visible and is never presented as completed analysis.
11. **Human agency.** Advocates retain responsibility for representation decisions, legal interpretation, advice, strategy and decisions.
12. **Modular and adaptable.** Components are independently testable and replaceable without weakening security boundaries.

## 3. The two-stage Evidence Intelligence Engine

The Engine separates an initial understanding of a potential matter from full analysis of an accepted matter. It does not activate all six agents for every uploaded case.

### Stage 1 — Preliminary Case Assessment

An authorised legal-assistance request and document upload start Stage 1 automatically after secure intake, extraction and privacy validation.

The **Case Intake and Assessment Agent** prepares a source-linked preliminary brief for the advocate. It explains what the matter is about, including:
- The apparent nature of the legal-assistance request.
- The parties and entities involved.
- Allegations, charges or claims appearing in the uploaded documents.
- Procedural history and significant dates.
- Custody-related concerns, upcoming court dates and other urgent issues.
- Missing documents and information.
- Inconsistencies and questions requiring clarification.
- Source references for every factual statement.

The agent distinguishes what a document records, what a person alleges, what the client reports, what the system infers and what remains unclear. It does not invent facts or decide whether representation is accepted.

**Stage 1 privacy and identity flow**

The original documents remain in HAKI's private storage. Trusted extraction and OCR, identifier detection, contextual re-identification assessment, case-scoped pseudonymisation and privacy validation take place before external AI processing. The Case Intake and Assessment Agent receives only the minimum necessary, privacy-validated pseudonymised content.

The preliminary brief undergoes source and output checks. A separate server-side reconstruction service resolves the internal tokens through the protected mapping vault before the brief reaches the authorised advocate. The advocate sees actual names and identities, not pseudonyms.

The advocate reviews the brief and records one of the following decisions:
- Accept representation.
- Request further information or documents.
- Decline representation.
- Refer the matter to another service or advocate.

Urgent issues are surfaced immediately; they do not wait for the representation decision.

### Stage 2 — Full Case Processing

After accepting representation, the advocate initiates detailed analysis using the dedicated **Full Case Processing** control in the advocate workspace.

Selecting the control starts case-scoped privacy preparation. HAKI:
1. Identifies direct and contextual identifiers across the relevant case documents.
2. Generates consistent case-scoped pseudonyms.
3. Checks token consistency across documents and relationships.
4. Assesses contextual re-identification risk.
5. Checks that the privacy transformations preserve evidential meaning.
6. Presents the pseudonymisation review, warnings and unresolved items to the advocate.

The advocate checks and approves or corrects the proposed pseudonymisation. External analytical processing remains blocked until the required approval is recorded. Corrections are recorded and affected checks are run again.

After approval, the Intelligence Orchestrator schedules the five specialised agents using approved, task-scoped pseudonymised content.

**The five Stage 2 agents**

1. **Document Intelligence Agent** — classifies documents, structures extracted information and reports extraction limitations.
2. **Evidence Analyst Agent** — identifies factual propositions, distinguishes allegations and observations from inference, and links propositions to supporting and contradicting passages.
3. **Chronology and Contradiction Agent** — builds source-linked timelines and identifies inconsistencies across documents, dates, sequences and accounts without silently resolving them.
4. **Kenyan Legal Research Agent** — identifies legal issues and retrieves traceable Kenyan legislation and judicial authorities, including relevant and contrary authority.
5. **Adversarial Review Agent** — challenges unsupported assertions, tests alternative interpretations and surfaces evidential or legal gaps.

The agents coordinate through the Intelligence Orchestrator. They exchange structured outputs and work from minimum-necessary, task-specific context. They do not access the identity-mapping vault.

**Verification, quality control and identity reconstruction**

The Verification Engine checks quotations against extracted source text, page references, dates, arithmetic and legal citation metadata where deterministic checks are available. The Quality Control Engine checks completeness, agent failures, missing source links and unresolved verification results.

Agent outputs remain pseudonymised through analysis, verification and quality control. After those stages finish, a separate server-side reconstruction service resolves identities using the protected token-mapping vault. The advocate-facing Evidence Ledger and workspace then present actual names and identities, source references, uncertainty and limitations.

Advocates do not work from pseudonym-only reports and do not manually decode tokens.

## 4. Common document intake and trusted privacy boundary

### 4.1 Upload and registration

A person seeking assistance, authorised staff member or approved custodial kiosk submits a document through an authorised HAKI workflow.

HAKI:
- Stores the original document in existing private storage.
- Reuses the existing client, request, case and document identifiers.
- Records uploader, timestamp, storage reference and association context.
- Emits or records a trusted server-side document-ingested event.
- Creates an idempotent processing job.

Raw document text and identity-mapping data are excluded from exposed event payloads.

### 4.2 Association and file validation

The ingestion service confirms association with a client, intake request or case. A document without a confirmed association enters a restricted pending-association state. HAKI does not analyse it against an assumed or unrelated matter.

The service validates file type, size, integrity, extraction support and security scan status where available.

### 4.3 Trusted extraction and OCR

The trusted document-processing boundary extracts text from supported digital documents and runs OCR on scanned documents through the configured, approved OCR service. It preserves document, page and passage references and flags unreadable or incomplete content.

### 4.4 Identifier detection and contextual risk

Identifier detection operates inside the trusted boundary. It identifies direct identifiers and contextual details that increase re-identification risk, including combinations of dates, locations, relationships, occupations and distinctive circumstances.

Detection results retain confidence information. OCR and detection errors remain visible and are never silently treated as complete.

### 4.5 Pseudonymisation and privacy validation

Before content reaches an external model provider, direct identifiers are replaced with consistent, case-scoped pseudonyms where appropriate. Necessary relationships between people, events and documents remain intact. Dates, locations and other context receive task-specific treatment based on evidential relevance and privacy risk; indiscriminate masking does not destroy evidential meaning.

The original document remains unchanged. The identity-to-token mapping is stored separately in a protected vault. Analytical agents and external model providers do not receive the mapping vault.

The Privacy Validation Engine checks identifier coverage, token consistency, contextual disclosure risk and preservation of evidential meaning. It also confirms that each task uses only minimum-necessary content.

If required privacy checks fail or remain unresolved, external AI processing stops and the material enters a restricted review state. HAKI never falls back to sending unpseudonymised content.

Pseudonymisation reduces exposure but does not equal anonymisation. Contextual information remains capable of enabling re-identification and stays subject to safeguards.

## 5. Automatic identity reconstruction before advocate presentation

Identity reconstruction is a separate server-side service, not an agent capability.

It operates at two points:

- **Stage 1:** after source and output checks, before the preliminary case brief reaches the advocate.
- **Stage 2:** after agent analysis, verification and quality control, before findings reach the advocate-facing Evidence Ledger and workspace.

The service confirms current advocate assignment, role, case-level permissions and purpose; resolves only the required tokens; retrieves mappings from the protected vault; records each reconstruction event; and returns identity-resolved information only to the authorised HAKI workflow.

Analytical agents and external model providers never receive the mapping vault or perform identity reconstruction. Unresolved tokens are flagged for review and are never presented as identified persons.

## 6. Evidence Ledger and advocate workspace

The Evidence Ledger is the shared, persistent source record across both stages.

### Preliminary Evidence View

The preliminary view includes:
- Uploaded documents and source identifiers.
- Extracted information and page/passage references.
- Parties and entities.
- Allegations, charges and claims appearing in the documents.
- Procedural events and significant dates.
- Initial factual propositions and their source references.
- Urgency flags.
- Missing information and clarification questions.
- OCR limitations, uncertainty and unresolved issues.

The Case Intake and Assessment Agent prepares the preliminary brief. The authorised advocate sees real names and identities and uses the brief to make the representation decision.

### Full Case Evidence Ledger

The full ledger is populated after the advocate initiates Full Case Processing and approves the pseudonymisation review. It includes:
- Candidate evidence propositions.
- Supporting and contradicting source passages.
- Chronology and timeline events.
- Potential contradictions and unresolved differences.
- Kenyan legal research and authority references.
- Adversarial review observations.
- Verification and quality-control results.
- Evidential gaps and follow-up questions.
- Advocate annotations, corrections and decisions.
- Processing history and version relationships.

Internal processing records retain case-scoped tokens. The advocate-facing Evidence Ledger displays identity-resolved findings and actual names and identities.

### Evidence traceability and versioning

Each evidence entry retains case and source-document identifiers, immutable source version or checksum reference, page/paragraph/passage location, source quotation or extracted-text reference, candidate proposition and classification, origin (extraction, inference, legal authority or advocate annotation), processing versions, verification status, limitations, links to supporting and contradicting entries, and advocate review history.

New documents trigger an assessment of affected evidence entries, timeline events and analysis dependencies. Prior findings remain versioned and traceable; HAKI does not silently overwrite earlier analysis.

## 7. Orchestration, verification and quality control

**Intelligence Orchestrator**
- Receives trusted document-ingested events and starts Stage 1 preliminary assessment.
- Records the advocate's representation decision.
- Enables Stage 2 only after representation acceptance, advocate initiation and privacy-review approval.
- Confirms case association and service permissions.
- Creates idempotent jobs and tracks task dependencies.
- Sends minimum-necessary pseudonymised context to agents.
- Coordinates asynchronous execution, retries and recovery.
- Prevents cross-case context leakage and duplicate ledger entries.
- Records relevant model, prompt and processing versions.

**Verification Engine**
- Checks quotations against extracted source text.
- Confirms document, page and passage references.
- Checks dates, ordering and arithmetic.
- Checks legal citation metadata and source retrieval where deterministic validation is available.
- Reports passed, failed, unable-to-verify and human-review-required results.
- Does not treat agreement between models as independent verification.

**Quality Control Engine**
- Checks document-processing completeness, agent failures, missing source links, unresolved verification failures and incomplete downstream tasks.
- Prevents incomplete work from being labelled complete.
- Produces an explicit quality report and warning state.

## 8. Trust and Privacy Infrastructure

Trust and Privacy Infrastructure protects the entire platform, not just the final AI stage.

It includes authentication and case-level authorisation; private document storage; identifier detection and contextual risk assessment; task-scoped pseudonymisation; a separately protected identity-mapping vault; controlled server-side identity reconstruction; RLS and least-privilege service access; a secure model gateway; prompt-injection protections; auditability without raw sensitive content in logs; retention, deletion, backup and incident-response controls; and kiosk lockdown and session isolation.

See [Pseudonymisation Architecture](privacy/PSEUDONYMISATION-ARCHITECTURE.md), [Token Mapping Vault](privacy/TOKEN-MAPPING-VAULT.md), [Secure Reconstruction](privacy/SECURE-RECONSTRUCTION.md) and [Privacy-Preserving AI](PRIVACY-PRESERVING-AI.md).

## 9. Custodial access infrastructure

YOLARA has started exploring how HAKI kiosks extend the same digital legal-assistance service into prisons and correctional facilities. Feasibility testing has started at **Nairobi Industrial Area Remand Prison**.

The kiosk access model connects a person in custody to HAKI's established intake and document-submission workflows. The technical feasibility work covers a restricted Windows 11 Pro device, touchscreen access, a locked-down browser, controlled scanning, a local .NET 8 Scanner Bridge, session isolation and secure session teardown.

The kiosk work remains at feasibility and institutional-engagement stage. It is not an operational prison service, completed pilot or approved prison-wide deployment. Testing and implementation within a custodial facility follow the required institutional approvals and agreed procedures.

The kiosk complements the wider legal-assistance process. Confidential consultations, physical prison visits and court processes remain part of legal representation where the matter requires them.

## 10. Two-stage system flow

~~~mermaid
flowchart TD
    A["Client, authorised staff or approved kiosk uploads document"] --> B["Private HAKI storage"]
    B --> C["Trusted extraction and OCR"]
    C --> D["Identifier detection and contextual risk assessment"]
    D --> E["Task-scoped pseudonymisation"]
    E --> F["Privacy validation"]
    F -->|Failed| X["Restricted privacy review"]
    F -->|Passed| G["Stage 1: Case Intake and Assessment Agent"]
    G --> H["Source and output verification"]
    H --> I["Server-side identity reconstruction"]
    I --> J["Identity-resolved preliminary case brief"]
    J --> K["Advocate representation decision"]
    K -->|Request information| L["Additional intake"]
    K -->|Decline or refer| M["Retention, deletion or referral workflow"]
    K -->|Accept| N["Dedicated Full Case Processing control"]
    N --> O["Case-scoped pseudonymisation and privacy review"]
    O -->|Correction| P["Advocate correction and revalidation"]
    P --> O
    O -->|Approved| Q["Five Stage 2 analytical agents"]
    Q --> R["Verification Engine"]
    R --> S["Quality Control Engine"]
    S --> T["Server-side identity reconstruction"]
    T --> U["Identity-resolved Evidence Ledger and advocate workspace"]
~~~

The diagram separates automatic preliminary assessment from advocate-initiated full case processing. Original documents and identity mappings remain inside the trusted HAKI boundary. External analytical processing receives only approved task-scoped pseudonymised content.

## 11. Implementation and safety boundaries

Implementation extends the existing HAKI application, database, document storage, upload events, authentication, roles, RLS policies and configured OCR or pseudonymisation services.

Integration preserves existing upload pathways and case/document identifiers, uses additive backward-compatible schema changes, keeps credentials server-side, prevents cross-case access and uses synthetic case material for initial testing. Platform Status records which components are operational and which remain in development.

The two-stage intelligence architecture, six agent roles, Full Case Processing control, privacy approval gate and automatic identity reconstruction are specified for development. They are not represented as operational until implemented and validated through end-to-end synthetic testing.

## 12. Intended contribution

HAKI brings digital access, secure custodial access and privacy-conscious legal intelligence together to help grassroots legal-aid organisations extend their reach while protecting the people who rely on them.
