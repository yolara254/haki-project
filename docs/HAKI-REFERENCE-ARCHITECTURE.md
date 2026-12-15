# HAKI reference architecture
## Integrated digital justice infrastructure

## 1. Architectural purpose

HAKI is one integrated digital justice platform. It connects people seeking legal assistance, including people who may access the service through an authorised custodial kiosk, with advocates and the tools needed to manage and examine case information.

The architecture has three connected capabilities:

1. **Digital access to legal assistance** — online intake, document submission and case-management workflows.
2. **Custodial access infrastructure** — a controlled kiosk model being assessed as an access channel into the same HAKI platform.
3. **Advocate legal intelligence** — privacy-conscious document and evidence analysis intended to help authorised advocates work systematically with complex case information.

A cross-cutting **Trust and Privacy Infrastructure** protects all three capabilities. It includes identity protection, pseudonymisation, access control, secure processing, auditability and lifecycle governance.

This is a reference design, not a claim that every component is implemented or production-ready. See [Platform Status](PLATFORM-STATUS.md).

## 2. Core architectural principles

1. **Access to justice is the purpose.** Technology should reduce avoidable barriers to legal assistance and strengthen the work that follows.
2. **One connected platform.** Online access, custodial access, case management and advocate intelligence use the same governed HAKI environment.
3. **Upload-triggered processing.** A document entering HAKI through an authorised workflow should automatically enter the document-ingestion pipeline; routine processing must not depend on an advocate re-uploading it or pressing an analysis button.
4. **Pseudonymisation before model analysis.** After trusted extraction and identifier detection, task-scoped pseudonymised content should be prepared before it is sent to analytical agents or external model providers.
5. **Identity mapping is separate.** The token-to-identity mapping is protected separately and is never part of an agent's input.
6. **Evidence before inference.** Analytical claims remain traceable to source documents, pages and passages.
7. **Originals remain authoritative.** AI-derived text and analysis never replace the original document.
8. **Least privilege.** Every user, service and agent receives only the access needed for an authorised role, case and task.
9. **Incremental processing.** New documents should trigger analysis of affected material and dependencies, not unnecessary reprocessing of every document and finding.
10. **Fail safely.** Failed extraction, agent execution or verification must be visible and must not be presented as completed analysis.
11. **Human agency.** Advocates retain responsibility for legal interpretation, advice, strategy and decisions.
12. **Modular and adaptable.** Components can be independently tested and replaced without weakening security boundaries.

## 3. Three connected capabilities

### A. Digital access to legal assistance

The existing HAKI platform supports the online legal-assistance journey, including registration, requests and intake, document submission, case records, permitted case updates and advocate workflows.

Documents may enter through initial legal-assistance requests, client submissions during intake, additional submissions to an existing matter, authorised staff submissions, or an authorised custodial kiosk workflow if and when approved and available.

The document-intelligence pipeline is attached to these existing upload pathways. It must reuse existing case, request, client and document identifiers rather than creating a second case-management system.

### B. Custodial access infrastructure

The kiosk is a proposed physical access channel into the same HAKI service. Feasibility work focuses on Nairobi Industrial Area Prison. The proposed model includes a restricted Windows 11 Pro device, touchscreen, locked-down browser, controlled scanning, a local .NET 8 Scanner Bridge design, session isolation and secure session teardown.

The kiosk may allow an authorised person in custody to submit a request or documents through the same HAKI intake and document-ingestion pathway. It is not a separate prison application and does not replace necessary confidential consultations, physical visits or court processes.

The kiosk remains at feasibility and institutional-engagement stage. This document does not claim an operational prison service, completed pilot or prison-wide approval. Any testing or deployment is subject to institutional approvals and agreed procedures.

### C. Advocate legal intelligence

The proposed Evidence Intelligence Engine supports authorised advocates by turning incoming documents into source-linked, reviewable case information. It comprises Document Intelligence, Evidence Analysis and the Evidence Ledger, Chronology and Contradiction Analysis, Kenyan Legal Research, Adversarial Review, Deterministic Verification, Quality Control, and advocate review and reporting.

The agents are proposed analytical roles, not a claim that five independent deployed agents currently exist. Their intended responsibilities are specified in [Agent Specifications](agents/AGENT-SPECIFICATIONS.md).

## 4. Event-driven document ingestion

### 4.1 Trigger

A successful document upload through an authorised HAKI workflow emits or records a document-ingested event. The event should identify the document, uploader, upload time, associated client/request/case context and storage reference. It must not contain raw document text or identity mapping data in an exposed event payload.

### 4.2 Intake and association

The ingestion service validates file type, size and integrity; stores the original in existing private storage; registers processing metadata; confirms association with a client, intake request or case; and creates an idempotent processing job.

If a document cannot yet be safely associated with a case, it enters a restricted pending-association state. It must not be analysed against an assumed or unrelated matter.

### 4.3 Extraction and trusted identifier detection

The trusted document-processing boundary extracts text from supported digital documents and invokes OCR for scanned documents where an approved OCR service is configured. It preserves document, page and passage references and flags unreadable or incomplete content.

Identifier detection operates within this trusted boundary. It identifies direct identifiers and contextual details that may increase re-identification risk. Detection results are confidence-labelled; OCR and detection errors must remain visible.

### 4.4 Pseudonymisation boundary

Before case content is sent to analytical agents or an external model provider, direct identifiers are replaced with consistent, case-scoped pseudonyms where appropriate. Necessary relationships between people, events and documents are preserved. Dates, locations and other context are masked only when the task and risk assessment justify it; indiscriminate masking must not destroy evidential meaning.

The original document remains unchanged. The identity-to-token mapping is stored separately in a protected vault. Agents receive only the minimum pseudonymised content needed for their task.

Pseudonymisation is not anonymisation. Contextual information may still permit re-identification and requires safeguards.

### 4.5 Automatic agent orchestration

Once extraction and privacy preparation are complete, the orchestrator automatically schedules relevant downstream tasks. The standard workflow does not require an advocate to initiate analysis. Advocates may request additional targeted analysis, but that is an optional professional control rather than the normal ingestion trigger.

### 4.6 Ledger, verification and review

Agent outputs are stored as draft, source-linked records. Verification and quality-control services run on those outputs. The Evidence Ledger is updated with new, changed and unresolved findings. The advocate workspace presents processing status and reviewable results; AI output does not become an established fact or advocate conclusion automatically.

See [Automatic Document Ingestion](architecture/AUTOMATIC-DOCUMENT-INGESTION.md), [Intelligence Orchestration](architecture/INTELLIGENCE-ORCHESTRATION.md) and [Evidence Ledger](../evidence-ledger/EVIDENCE-LEDGER.md).

## 5. Five-agent analytical layer

The five agents operate on task-scoped pseudonymised content and source references:

1. **Document Intelligence Agent** — classifies documents, extracts text and structured details, and reports extraction limitations.
2. **Evidence Analyst Agent** — creates candidate factual propositions linked to exact source passages and distinguishes source content from inference.
3. **Chronology and Contradiction Agent** — builds a source-linked timeline and flags potential inconsistencies without silently resolving them.
4. **Kenyan Legal Research Agent** — identifies legal issues and retrieves traceable Kenyan legal authorities, distinguishing verified source material from unverified leads.
5. **Adversarial Review Agent** — challenges unsupported assertions, identifies alternative interpretations and surfaces evidential or legal gaps.

Agents must not receive the identity mapping vault. Their outputs must include source references, uncertainty and limitations. Agent roles, inputs and outputs are described in [Agent Specifications](agents/AGENT-SPECIFICATIONS.md).

## 6. Orchestration, verification and quality control

**Intelligence Orchestrator**
- Receives trusted document-ingested events.
- Confirms case association and service permissions.
- Creates idempotent jobs and tracks dependencies.
- Sends the minimum task-scoped pseudonymised context to agents.
- Supports asynchronous execution, retries and recovery.
- Prevents cross-case context leakage and duplicate ledger entries.
- Records model, prompt and processing versions where appropriate.

**Verification Engine**
- Checks document and page references, quotations against extracted source text, date formats, arithmetic and legal citation metadata where deterministic checks are possible.
- Reports passed, failed, unable-to-verify and human-review-required results.
- Does not treat agreement between models as independent verification.

**Quality Control Engine**
- Checks document-processing completeness, agent failures, missing source links, unresolved verification failures and incomplete downstream tasks.
- Prevents an incomplete run from being labelled complete.
- Produces an explicit quality report and warning state.

## 7. Trust and Privacy Infrastructure

Trust and Privacy Infrastructure is a mandatory boundary across the entire platform, not a final-stage feature.

It includes authentication and case-level authorisation; private document storage; identifier detection and task-scoped pseudonymisation; a separately protected identity mapping vault; server-side-only identity reconstruction for authorised purposes; RLS and least-privilege service access; a secure model gateway; prompt-injection protections; auditability without raw sensitive content in logs; retention, deletion, backup and incident-response controls; and kiosk lockdown and session isolation where custodial access is approved.

See [Pseudonymisation Architecture](../privacy/PSEUDONYMISATION-ARCHITECTURE.md), [Token Mapping Vault](../privacy/TOKEN-MAPPING-VAULT.md) and [Secure Reconstruction](../privacy/SECURE-RECONSTRUCTION.md).

## 8. Conceptual system flow

~~~mermaid
flowchart TD
    A["Client, authorised staff or approved kiosk uploads document"] --> B["Existing HAKI upload and private storage"]
    B --> C["Document-ingested event and idempotent job"]
    C --> D["Case / request association check"]
    D -->|Unresolved| P["Restricted pending-association queue"]
    D -->|Associated| E["Trusted extraction and OCR where configured"]
    E --> F["Identifier detection and contextual risk assessment"]
    F --> G["Task-scoped pseudonymisation"]
    G --> H["Separate protected token mapping vault"]
    G --> I["Intelligence orchestrator"]
    I --> J["Document Intelligence"]
    J --> K["Evidence Analyst"]
    K --> L["Chronology and Contradiction"]
    K --> M["Kenyan Legal Research"]
    L --> N["Adversarial Review"]
    M --> N
    N --> O["Deterministic Verification"]
    O --> Q["Quality Control"]
    Q --> R["Versioned Evidence Ledger"]
    R --> S["Authorised advocate review"]
    S --> T["Approve, correct, reject or request targeted analysis"]
~~~

The diagram is conceptual. Production implementation must additionally define queue semantics, service identities, storage boundaries, retries, idempotency, retention and failure recovery.

## 9. Evidence traceability and versioning

Each candidate evidence entry should retain case and source-document identifiers, immutable source version or checksum reference, page/paragraph/passage location, source quotation or extracted-text reference, candidate proposition and classification, origin (extraction, inference, legal authority or advocate annotation), processing versions, verification status, limitations, links to supporting and contradicting entries, and advocate review history.

New documents may change the assessment of existing findings. The system should mark affected entries for reassessment and preserve prior versions rather than silently overwriting them.

## 10. Implementation and safety boundaries

Before implementation, inspect the actual HAKI application, database schema, document storage, upload events, authentication, roles, RLS policies and existing OCR or pseudonymisation services.

Implementation must extend existing upload pathways, reuse existing case and document identifiers, use additive backward-compatible schema changes, keep credentials server-side, prevent cross-case access, use synthetic case material for initial testing, validate identifier detection and pseudonymisation before external model processing, and avoid claiming proposed components are operational until tested.

A document-ingestion workflow is not complete merely because a file upload succeeds. Acceptance requires an end-to-end synthetic test from upload through privacy preparation, agent processing, verification, ledger update and advocate review.

## 11. Intended contribution

HAKI's longer-term ambition is to explore how digital access, secure custodial access and privacy-conscious legal intelligence can help grassroots legal-aid organisations extend their reach while protecting the people who rely on them.
