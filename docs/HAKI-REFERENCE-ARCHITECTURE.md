# HAKI reference architecture
## Integrated digital justice infrastructure

## 1. Architectural purpose

HAKI is an integrated digital justice platform developed by Young Offenders Legal Aid and Reform Advocacy (YOLARA) in Kenya. It connects people seeking legal assistance with advocates and the tools used to manage and examine case information.

HAKI brings three connected capabilities into one platform:

1. **Digital access to legal assistance** — online registration, legal-assistance requests, document submission, case information and advocate workflows.
2. **Custodial access infrastructure** — feasibility and institutional-engagement work exploring how HAKI kiosks could extend the same legal-assistance service into prisons and correctional facilities.
3. **Advocate legal intelligence** — one GPT-powered Legal Intelligence Engine that performs five specialised analytical functions through coordinated tasks after advocate review and privacy approval.

A cross-cutting **Trust and Privacy Infrastructure** protects all three capabilities through identity protection, pseudonymisation, access control, secure processing, auditability and information lifecycle governance.

## 2. Core architectural principles

1. **Access to justice is the purpose.** HAKI reduces practical and financial barriers between people and legal assistance.
2. **One connected platform.** Digital access, custodial access, case management and advocate intelligence operate within one governed HAKI environment.
3. **Advocate-led processing.** An advocate reviews the request and original material and authorises detailed AI-assisted analysis before any external model processing.
4. **Privacy before external model analysis.** Trusted extraction, identifier detection, contextual risk assessment, case-scoped pseudonymisation, privacy validation and explicit advocate approval precede external AI processing.
5. **Identity mapping is separate.** The token-to-identity mapping remains in a separately protected vault and is excluded from GPT inputs.
6. **Identity-resolved advocate experience.** Pseudonyms are an internal AI-processing protection. A separate permission-controlled server-side service reconstructs identities before findings reach the authorised advocate.
7. **Evidence before inference.** Analytical claims remain traceable to source documents, pages and passages.
8. **Originals remain authoritative.** AI-derived text and analysis never replace the original document.
9. **Least privilege.** Every user, service and task receives only the access required for its authorised role, case and purpose.
10. **Fail safely.** Failed extraction, privacy validation, task execution or verification remains visible and is never presented as completed analysis.
11. **Human agency.** Advocates retain responsibility for legal interpretation, advice, strategy, representation decisions and legal decisions.
12. **Modular and adaptable.** Components are independently testable and replaceable without weakening security boundaries.

## 3. GPT-powered Legal Intelligence Engine

HAKI is developing one GPT-powered Legal Intelligence Engine for authorised advocates. The same underlying GPT model performs five specialised analytical functions through separate, coordinated tasks. This preserves specialist analytical responsibilities without requiring five independent AI agents.

The engine does not begin by autonomously assessing whether a person should receive representation. An advocate first reviews the request and original material, assesses the matter and authorises detailed processing.

### Advocate-led preparation and privacy approval

Original documents remain unchanged in HAKI's private storage. Document-processing services extract text from digital documents and use OCR to read scanned pages. These services produce searchable, machine-readable text and preserve document/page references; they do not perform legal analysis.

A dedicated server-side privacy pipeline detects direct identifiers and contextual disclosure risks, then replaces identifying information with consistent, case-scoped pseudonymous references. The token-to-identity mapping remains in a separate protected server-side vault.

HAKI validates the pseudonymised material and presents it to the advocate. The advocate checks proposed replacements and contextual risks, corrects issues and explicitly approves the material before external AI processing. Failed validation or incomplete approval blocks external processing.

The GPT engine receives only approved pseudonymised text and controlled document/page references required for its tasks. It does not receive original identifiable files or access to the identity-mapping vault.

### Five specialised analytical functions

1. **Document Intelligence** — classifies documents, identifies purpose and structure, organises extracted information and locates important passages.
2. **Evidence Analysis** — identifies candidate propositions, supporting and contradicting passages, evidential gaps and questions requiring investigation.
3. **Chronology and Contradiction Analysis** — constructs source-linked timelines and identifies conflicting accounts, dates and sequences without silently resolving them.
4. **Kenyan Legal Research** — researches relevant Kenyan legislation, case law and legal principles using appropriate sources and records traceable references.
5. **Adversarial Review** — challenges unsupported assertions, tests alternative interpretations and identifies legal and evidential weaknesses.

The **AI Intelligence Orchestrator** sequences tasks, supplies minimum-necessary case context, validates structured outputs and manages dependencies, case isolation and recovery. It is a backend coordination service, not an AI agent.

### Independent verification, quality control and identity reconstruction

Independent Verification checks deterministic properties such as quotations against approved source text, page references, dates, arithmetic and citation metadata where possible. Quality Control checks completeness, missing links, failed tasks and unresolved verification results. Neither process treats model agreement as independent verification or a source-reference check as proof that an allegation is true.

After analysis, verification and quality control, a separate permission-controlled server-side service resolves only the identities required for the authorised advocate view. The Evidence Ledger and workspace present identity-resolved findings, original source references, uncertainty and limitations.

### Professional accountability

The advocate reviews, corrects, rejects, annotates and decides how findings are used. The GPT engine does not accept representation, decide legal issues, resolve factual disputes or submit legal documents. It does not decide guilt, innocence, plea, bail, sentencing, detention or other matters affecting liberty or legal rights.

## 4. Common document intake and trusted privacy boundary

### 4.1 Upload and registration

A person seeking assistance, authorised staff member or approved custodial access point submits a document through an authorised HAKI workflow.

HAKI stores the original document in existing private storage, reuses existing client/request/case/document identifiers, records uploader and association context, and excludes raw document text and identity-mapping data from exposed event payloads.

### 4.2 Association and file validation

The ingestion service confirms association with a client, request or case. A document without a confirmed association enters a restricted pending-association state. HAKI does not analyse it against an assumed or unrelated matter.

The service validates file type, size, integrity, extraction support and security scan status where available.

### 4.3 Trusted extraction and OCR

The trusted document-processing boundary extracts text from supported digital documents and runs OCR on scanned documents through an approved processing service. It preserves document, page and passage references and flags unreadable or incomplete content.

Extraction and OCR are document-processing services. They make the content machine-readable; they do not make legal judgments or independently perform case analysis.

### 4.4 Identifier detection and contextual risk

Identifier detection operates inside the trusted HAKI privacy boundary. It identifies direct identifiers and contextual details that increase re-identification risk, including combinations of dates, locations, relationships, occupations and distinctive circumstances.

Detection results retain confidence and uncertainty information. Unknown or ambiguous identifiers are routed for authorised review.

### 4.5 Pseudonymisation and privacy validation

A server-side privacy service applies consistent case-scoped pseudonymous references to extracted text. The mapping is stored separately in the protected identity vault. Privacy validation checks identifier coverage, token consistency, contextual disclosure risk and preservation of evidential meaning.

The advocate reviews the proposed pseudonymised material, corrects issues and explicitly approves it before external AI processing. Failed checks or missing approval block processing. Pseudonymisation reduces exposure; it does not guarantee anonymity.

## 5. Identity reconstruction before advocate presentation

Identity reconstruction is a separate server-side service, not a GPT task or agent capability.

After GPT analysis, independent verification and quality control, the service confirms current advocate assignment, role, case-level permissions and purpose; resolves only the tokens required for the authorised advocate view; retrieves mappings from the protected vault; records reconstruction events without copying identity values into ordinary logs; and returns identity-resolved information only to the authorised HAKI workflow.

The GPT engine and external model provider never receive the mapping vault or perform identity reconstruction. Unresolved tokens are flagged for review and are never silently presented as identified persons.

## 6. Evidence Ledger and advocate workspace

The Evidence Ledger is the persistent, source-linked record of information extracted or developed from case documents. It distinguishes original source material, extracted text and OCR results, GPT-generated propositions and analysis, verification and quality-control results, and advocate annotations, corrections and decisions.

Every factual proposition retains document, page or passage references. A source-reference check does not establish that the underlying allegation is true. The advocate-facing workspace presents identity-resolved findings, uncertainty and limitations to authorised advocates.

## 7. Orchestration, verification and quality control

**AI Intelligence Orchestrator**
- Receives trusted processing events after advocate authorisation and privacy approval.
- Confirms case association and service permissions.
- Creates idempotent jobs and tracks task dependencies.
- Sends minimum-necessary approved pseudonymised context to the GPT engine.
- Coordinates the five analytical functions and their structured outputs.
- Prevents cross-case context leakage and duplicate ledger entries.
- Records relevant task, model, prompt and processing versions.

**Independent Verification**
- Checks quotations against approved extracted source text.
- Confirms document, page and passage references.
- Checks dates, ordering and arithmetic.
- Checks legal citation metadata and source retrieval where deterministic validation is available.
- Reports passed, failed, unable-to-verify and human-review-required results.
- Does not treat agreement between model outputs as independent verification.

**Quality Control**
- Checks document-processing completeness, task failures, missing source links, unresolved verification failures and incomplete downstream tasks.
- Prevents incomplete work from being labelled complete.
- Produces an explicit quality report and warning state.

## 8. Trust and Privacy Infrastructure

Trust and Privacy Infrastructure protects the entire platform, not just the AI workflow. It includes authentication and case-level authorisation; private document storage; identifier detection and contextual risk assessment; task-scoped pseudonymisation; a separately protected identity-mapping vault; controlled server-side identity reconstruction; RLS and least-privilege service access; prompt-injection protections; auditability without raw sensitive content in logs; retention, deletion, backup and incident-response controls; and kiosk lockdown and session isolation.

See [Pseudonymisation Architecture](privacy/PSEUDONYMISATION-ARCHITECTURE.md), [Token Mapping Vault](privacy/TOKEN-MAPPING-VAULT.md), [Secure Reconstruction](privacy/SECURE-RECONSTRUCTION.md) and [Privacy-Preserving AI](PRIVACY-PRESERVING-AI.md).

## 9. Custodial access infrastructure

YOLARA is exploring how HAKI kiosks could extend the same digital legal-assistance service into prisons and correctional facilities. Feasibility and institutional-engagement work concerns Nairobi Industrial Area Remand Prison.

The technical feasibility work covers a restricted Windows 11 Pro device, touchscreen access, a locked-down browser, controlled scanning, a local scanner integration service, session isolation and secure session teardown.

The kiosk work remains at feasibility and institutional-engagement stage. It is not an operational prison service, completed pilot or approved prison-wide deployment. Testing and implementation within a custodial facility follow the required institutional approvals and agreed procedures.

The kiosk complements the wider legal-assistance process. Confidential consultations, physical prison visits and court processes remain part of legal representation where the matter requires them.

## 10. Advocate-led GPT system flow

~~~mermaid
flowchart TD
    A["Person submits request and documents"] --> B["Originals stored unchanged in HAKI"]
    B --> C["Advocate reviews request and original material"]
    C --> D{"Advocate authorises detailed processing?"}
    D -->|No| E["Human legal assessment continues"]
    D -->|Yes| F["Document extraction and OCR"]
    F --> G["Identifier and contextual risk detection"]
    G --> H["Case-scoped pseudonymisation"]
    H --> I["Privacy validation"]
    I -->|Failed| J["Hold for authorised correction"]
    I -->|Passed| K["Advocate review and explicit approval"]
    K --> L{"Approved?"}
    L -->|No| J
    L -->|Yes| M["One GPT-powered Legal Intelligence Engine"]
    M --> N["Five coordinated analytical functions"]
    N --> O["Independent Verification"]
    O --> P["Quality Control"]
    P --> Q["Separate server-side identity reconstruction"]
    Q --> R["Identity-resolved Evidence Ledger and advocate workspace"]
    R --> S["Advocate reviews and decides what to use"]
~~~

Original documents and identity mappings remain within their respective protected HAKI boundaries. External model processing receives approved pseudonymised text and controlled source references only.

## 11. Implementation and safety boundaries

The architecture extends the existing HAKI application, database, document storage, upload workflows, authentication, roles, RLS policies and document-processing foundation.

Integration preserves existing upload pathways and case/document identifiers, uses additive and backward-compatible schema changes, keeps credentials server-side, prevents cross-case access and uses synthetic case material for initial testing.

The GPT-powered Legal Intelligence Engine, five analytical functions, advocate privacy approval workflow, verification, quality control and identity reconstruction remain in development and require end-to-end synthetic validation before claims of validated legal-intelligence performance.

## 12. Intended contribution

HAKI brings digital access, secure custodial access and privacy-conscious legal intelligence together to help grassroots legal-aid organisations extend their reach while protecting the people who rely on them.
