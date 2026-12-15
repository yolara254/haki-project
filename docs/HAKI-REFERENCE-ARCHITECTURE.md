# HAKI reference architecture
## Integrated digital justice infrastructure

## 1. Architectural purpose

HAKI is one integrated digital justice platform. It connects people seeking legal assistance with advocates and the tools used to manage and examine case information. The platform supports online access today, with custodial access and advocate legal intelligence developed as connected workstreams.

The architecture has three connected capabilities:

1. **Digital access to legal assistance** — online registration, intake, document submission and case-management workflows.
2. **Custodial access infrastructure** — a controlled kiosk environment that extends the HAKI service into custodial settings. The kiosk work is at feasibility and institutional-engagement stage.
3. **Advocate legal intelligence** — privacy-conscious document and evidence analysis that equips authorised advocates to work systematically with complex case information. The legal-intelligence capabilities are in development.

A cross-cutting **Trust and Privacy Infrastructure** protects all three capabilities. It brings together identity protection, pseudonymisation, access control, secure processing, auditability and information lifecycle governance.

The implementation status of each capability is recorded in [Platform Status](PLATFORM-STATUS.md).

## 2. Core architectural principles

1. **Access to justice is the purpose.** HAKI reduces avoidable barriers to legal assistance and strengthens the work that follows.
2. **One connected platform.** Online access, custodial access, case management and advocate intelligence operate within one governed HAKI environment.
3. **Upload-triggered processing.** A document submitted through an authorised HAKI workflow automatically enters the document-ingestion pipeline.
4. **Pseudonymisation before model analysis.** Trusted extraction and identifier detection precede task-scoped pseudonymisation. Analytical agents and external model providers receive only the approved pseudonymised content required for their task.
5. **Identity mapping is separate.** The token-to-identity mapping remains in a separately protected vault and is excluded from agent inputs.
6. **Evidence before inference.** Analytical claims remain traceable to source documents, pages and passages.
7. **Originals remain authoritative.** AI-derived text and analysis never replace the original document.
8. **Least privilege.** Every user, service and agent receives only the access required for its authorised role, case and task.
9. **Incremental processing.** New documents trigger analysis of affected material and dependencies. Unaffected documents and findings are not needlessly reprocessed.
10. **Fail safely.** Failed extraction, agent execution or verification remains visible and is never presented as completed analysis.
11. **Human agency.** Advocates retain responsibility for legal interpretation, advice, strategy and decisions.
12. **Modular and adaptable.** Components are independently testable and replaceable without weakening security boundaries.

## 3. Three connected capabilities

### A. Digital access to legal assistance

The HAKI platform supports the online legal-assistance journey, including registration, requests and intake, document submission, case records, permitted case updates and advocate workflows.

Documents enter through initial legal-assistance requests, client submissions during intake, additional submissions to an existing matter and authorised staff submissions. The custodial kiosk workflow joins these same pathways following institutional approval and operational readiness.

The document-intelligence pipeline connects to the existing upload pathways. It reuses existing case, request, client and document identifiers and preserves HAKI's existing case-management structure.

### B. Custodial access infrastructure

We have started exploring how HAKI kiosks can be used to extend the same digital legal-assistance service into prisons and correctional facilities. We have started testing feasibility at Nairobi Industrial Area Remand Prison, including a restricted Windows 11 Pro device, touchscreen access, a locked-down browser, controlled scanning, a local .NET 8 Scanner Bridge, session isolation and secure session teardown.

The kiosk connects a person in custody to HAKI's established intake and document-submission workflows. It provides a controlled route to request legal assistance and submit relevant documents without requiring unrestricted internet or personal device access.

The kiosk complements the wider legal-assistance process. Confidential consultations, physical prison visits and court processes remain part of legal representation where the matter requires them.


### C. Advocate legal intelligence

The HAKI Evidence Intelligence Engine equips authorised advocates with source-linked, reviewable case information. Its analytical capabilities comprise Document Intelligence, Evidence Analysis and the Evidence Ledger, Chronology and Contradiction Analysis, Kenyan Legal Research, Adversarial Review, Deterministic Verification, Quality Control, and advocate review and reporting.

It uses five specialised agents with defined roles, inputs, outputs and safeguards. Their responsibilities are set out in [Agent Specifications](agents/AGENT-SPECIFICATIONS.md). The agent layer is in development and operates within the architecture's privacy, source-traceability and human-review controls.

## 4. Event-driven document ingestion

### 4.1 Trigger

A successful document upload through an authorised HAKI workflow emits or records a trusted document-ingested event. The event identifies the document, uploader, upload time, associated client/request/case context and storage reference. It excludes raw document text and identity-mapping data from exposed event payloads.

### 4.2 Intake and association

The ingestion service validates file type, size and integrity; stores the original in existing private storage; registers processing metadata; confirms association with a client, intake request or case; and creates an idempotent processing job.

A document without a confirmed case association enters a restricted pending-association state. The system does not analyse it against an assumed or unrelated matter.

### 4.3 Extraction and trusted identifier detection

The trusted document-processing boundary extracts text from supported digital documents and runs OCR on scanned documents through the configured, approved OCR service. It preserves document, page and passage references and flags unreadable or incomplete content.

Identifier detection operates within this trusted boundary. It identifies direct identifiers and contextual details that increase re-identification risk. Detection results carry confidence information, and OCR or detection errors remain visible.

### 4.4 Pseudonymisation boundary

Before case content reaches analytical agents or an external model provider, direct identifiers are replaced with consistent, case-scoped pseudonyms where appropriate. Necessary relationships between people, events and documents remain intact. Dates, locations and other context receive task-specific treatment based on evidential relevance and privacy risk; indiscriminate masking does not destroy evidential meaning.

The original document remains unchanged. The identity-to-token mapping is stored separately in a protected vault. Agents receive only the minimum pseudonymised content required for their task.

**Controlled re-identification before advocate presentation**

Pseudonyms are an internal privacy control for processing, not the format of the information presented to an advocate. After agent analysis, verification and quality control, a separate server-side reconstruction service resolves the case-scoped tokens in the findings using the protected token-mapping vault. It then prepares the advocate-facing findings with the corresponding real names and identities, while preserving source references and the distinction between evidence, inference and uncertainty. The advocate therefore sees who each finding concerns and does not have to interpret pseudonyms or manually decode identities.

Re-identification is limited to authorised advocate roles, case-level permissions and the relevant case. Every reconstruction is access-controlled and auditable. Analytical agents and external model providers never receive the mapping vault or perform identity reconstruction. The reconstruction service returns identity-resolved information only to the authorised advocate workspace. If a token cannot be reliably resolved, the affected finding is flagged for review rather than presented as if its identity were known.

Pseudonymisation is not anonymisation. Contextual information can still permit re-identification and remains subject to safeguards.

### 4.5 Automatic agent orchestration

After extraction and privacy preparation, the orchestrator automatically schedules the relevant downstream tasks. Advocates do not initiate routine analysis. They can request additional targeted analysis as an optional professional control, separate from the normal upload trigger.

### 4.6 Ledger, verification and review

Agent outputs are stored as draft, source-linked records using internal case-scoped tokens. Verification and quality-control services run on those outputs. Before findings are presented to an advocate, the server-side reconstruction service resolves the tokens to the corresponding real identities for that advocate's authorised case view. The Evidence Ledger and advocate workspace present identity-resolved findings, with source links, processing status, uncertainty and limitations visible. Advocates are not expected to work with pseudonyms. AI output does not become an established fact or advocate conclusion automatically.

See [Automatic Document Ingestion](architecture/AUTOMATIC-DOCUMENT-INGESTION.md), [Intelligence Orchestration](architecture/INTELLIGENCE-ORCHESTRATION.md) and [Evidence Ledger](evidence-ledger/EVIDENCE-LEDGER.md).

## 5. Five-agent analytical layer

The five agents operate internally on task-scoped pseudonymised content and source references. Their outputs retain the internal tokens until verification and quality control are complete; the reconstruction service then resolves those tokens before the findings reach the advocate-facing Evidence Ledger and workspace. Advocates see the real names and identities associated with each finding, subject to their case permissions.

1. **Document Intelligence Agent** — classifies documents, extracts text and structured details, and reports extraction limitations.
2. **Evidence Analyst Agent** — creates candidate factual propositions linked to exact source passages and distinguishes source content from inference.
3. **Chronology and Contradiction Agent** — builds a source-linked timeline and flags potential inconsistencies without silently resolving them.
4. **Kenyan Legal Research Agent** — identifies legal issues and retrieves traceable Kenyan legal authorities, distinguishing verified source material from research leads requiring professional confirmation.
5. **Adversarial Review Agent** — challenges unsupported assertions, identifies alternative interpretations and surfaces evidential or legal gaps.

Agents do not access the identity-mapping vault. Their outputs include source references, internal identity tokens, uncertainty and limitations. The separate reconstruction service resolves identity tokens after analysis and verification, before advocate presentation. Agent roles, inputs and outputs are detailed in [Agent Specifications](agents/AGENT-SPECIFICATIONS.md).

## 6. Orchestration, verification and quality control

**Intelligence Orchestrator**
- Receives trusted document-ingested events.
- Confirms case association and service permissions.
- Creates idempotent jobs and tracks dependencies.
- Sends the minimum task-scoped pseudonymised context to agents.
- Coordinates asynchronous execution, retries and recovery.
- Prevents cross-case context leakage and duplicate ledger entries.
- Records model, prompt and processing versions where appropriate.

**Verification Engine**
- Checks document and page references, quotations against extracted source text, date formats, arithmetic and legal citation metadata where deterministic checks are available.
- Reports passed, failed, unable-to-verify and human-review-required results.
- Does not treat agreement between models as independent verification.

**Quality Control Engine**
- Checks document-processing completeness, agent failures, missing source links, unresolved verification failures and incomplete downstream tasks.
- Prevents an incomplete run from being labelled complete.
- Produces an explicit quality report and warning state.

## 7. Trust and Privacy Infrastructure

Trust and Privacy Infrastructure is a mandatory boundary across the entire platform, not a final-stage feature.

It includes authentication and case-level authorisation; private document storage; identifier detection and task-scoped pseudonymisation; a separately protected identity-mapping vault; controlled, server-side re-identification and identity reconstruction for authorised purposes; RLS and least-privilege service access; a secure model gateway; prompt-injection protections; auditability without raw sensitive content in logs; retention, deletion, backup and incident-response controls; and kiosk lockdown and session isolation as part of custodial access readiness.

See [Pseudonymisation Architecture](privacy/PSEUDONYMISATION-ARCHITECTURE.md), [Token Mapping Vault](privacy/TOKEN-MAPPING-VAULT.md) and [Secure Reconstruction](privacy/SECURE-RECONSTRUCTION.md).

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
    Q --> U["Server-side identity reconstruction"]
    H --> U
    U --> R["Versioned Evidence Ledger: identity-resolved advocate view"]
    R --> S["Authorised advocate review"]
    S --> T["Approve, correct, reject or request targeted analysis"]
~~~

The flow shows the end-to-end processing sequence. Implementation controls cover queue semantics, service identities, storage boundaries, retries, idempotency, retention and failure recovery.

## 9. Evidence traceability and versioning

Each candidate evidence entry retains case and source-document identifiers, immutable source version or checksum reference, page/paragraph/passage location, source quotation or extracted-text reference, candidate proposition and classification, origin (extraction, inference, legal authority or advocate annotation), processing versions, verification status, limitations, links to supporting and contradicting entries, and advocate review history. Internal processing records retain case-scoped identity tokens. The authorised advocate-facing ledger resolves those tokens to real names and identities before display, so the advocate can immediately identify the person or entity discussed.

New documents can change the assessment of existing findings. The system marks affected entries for reassessment and preserves prior versions rather than silently overwriting them.

## 10. Implementation and safety boundaries

Implementation extends the existing HAKI application, database, document storage, upload events, authentication, roles, RLS policies and configured OCR or pseudonymisation services.

The integration preserves existing upload pathways and case/document identifiers, uses additive backward-compatible schema changes, keeps credentials server-side, prevents cross-case access, uses synthetic case material for initial testing, and validates identifier detection and pseudonymisation before external model processing. Platform Status records which components are operational and which remain in development.

A document-ingestion workflow is complete only after an end-to-end synthetic test verifies upload, privacy preparation, agent processing, verification, ledger update and advocate review.

## 11. Intended contribution

HAKI brings digital access, secure custodial access and privacy-conscious legal intelligence together to help grassroots legal-aid organisations extend their reach while protecting the people who rely on them.
