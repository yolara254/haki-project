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
3. **Two-stage intelligence.** An authorised intake upload starts preliminary case assessment. Full Case Processing starts only after an advocate accepts representation and initiates the dedicated control in the advocate workspace.
4. **Privacy before external model analysis.** Trusted extraction, identifier detection, contextual risk assessment, task-scoped pseudonymisation and privacy validation precede external model processing in both stages. Stage 2 also includes advocate review and approval of the proposed pseudonymisation.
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

The document-intelligence pipeline connects to the existing upload pathways. It reuses existing case, request, client and document identifiers and preserves HAKI's existing case-management structure. Intake uploads automatically enter Stage 1; they do not automatically activate the five-agent full case analysis.

### B. Custodial access infrastructure

We have started exploring how HAKI kiosks can be used to extend the same digital legal-assistance service into prisons and correctional facilities. We have started testing feasibility at Nairobi Industrial Area Remand Prison, including a restricted Windows 11 Pro device, touchscreen access, a locked-down browser, controlled scanning, a local .NET 8 Scanner Bridge, session isolation and secure session teardown.

The kiosk connects a person in custody to HAKI's established intake and document-submission workflows. It provides a controlled route to request legal assistance and submit relevant documents without requiring unrestricted internet or personal device access.

The kiosk complements the wider legal-assistance process. Confidential consultations, physical prison visits and court processes remain part of legal representation where the matter requires them.


### C. Advocate legal intelligence

The HAKI Evidence Intelligence Engine operates in two stages. Stage 1 prepares a source-linked preliminary case brief to support the advocate's representation decision. Stage 2 provides full case intelligence after representation is accepted and the advocate initiates the dedicated **Full Case Processing** control.

The architecture uses six specialised agents: the Case Intake and Assessment Agent for Stage 1, and five analytical agents for Stage 2. Their roles, inputs, outputs and safeguards are specified in [Agent Specifications](agents/AGENT-SPECIFICATIONS.md). The agent layer is in development and operates within privacy, source-traceability, verification and human-review controls.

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

### 4.5 Stage 1 — Preliminary Case Assessment

An authorised intake upload starts preliminary assessment after trusted extraction, identifier detection, task-scoped pseudonymisation and privacy validation. The Case Intake and Assessment Agent prepares an evidence-linked brief covering the nature of the matter, parties, allegations, procedural history, important dates, urgency, missing information and questions requiring clarification. Every factual statement retains a source-document and page/passage reference.

Source checks run before the separate server-side reconstruction service resolves identities. The authorised advocate receives the preliminary brief with real names and identities, not pseudonyms, and decides whether to accept representation, request more information, decline or refer the matter. Urgent issues are surfaced immediately.

### 4.6 Stage 2 — Full Case Processing

After accepting representation, the advocate initiates full analysis through the dedicated **Full Case Processing** control in the advocate workspace. HAKI prepares case-scoped pseudonymisation, assesses contextual re-identification risk and presents a privacy review. The advocate approves or corrects the proposed pseudonymisation before external analytical processing begins.

The orchestrator then schedules the five specialised agents using approved, task-scoped pseudonymised content. Agent outputs remain pseudonymised through analysis, verification and quality control. A separate server-side reconstruction service resolves identities before findings reach the advocate-facing Evidence Ledger and workspace. The advocate sees actual names and identities, source references, uncertainty and limitations.

### 4.7 Verification, ledger and professional review

The Verification Engine checks quotations, page references, dates, arithmetic and legal citation metadata where deterministic checks are available. The Quality Control Engine checks completeness, agent failures, missing source links and unresolved verification results. Incomplete work remains visibly incomplete.

The Evidence Ledger stores versioned, source-linked findings. Internal processing records retain case-scoped tokens; the authorised advocate-facing view presents identity-resolved findings. AI output does not become an established fact or advocate conclusion automatically.

See [Automatic Document Ingestion](architecture/AUTOMATIC-DOCUMENT-INGESTION.md), [Intelligence Orchestration](architecture/INTELLIGENCE-ORCHESTRATION.md) and [Evidence Ledger](evidence-ledger/EVIDENCE-LEDGER.md).

## 5. Six-agent architecture

HAKI uses one agent for preliminary assessment and five agents for full case intelligence.

### Stage 1 agent

**Case Intake and Assessment Agent** — prepares an evidence-linked preliminary brief covering the matter, parties, allegations, procedural history, dates, urgency, missing information and clarification questions. It operates on privacy-validated pseudonymised content. Source checks and identity reconstruction run before the brief reaches the authorised advocate.

### Stage 2 agents

The five specialised agents operate on approved, task-scoped pseudonymised content after the advocate initiates Full Case Processing and approves the privacy review:

1. **Document Intelligence Agent** — classifies documents, structures extracted information and reports extraction limitations.
2. **Evidence Analyst Agent** — creates candidate factual propositions linked to exact source passages and distinguishes source content from inference.
3. **Chronology and Contradiction Agent** — builds a source-linked timeline and flags potential inconsistencies without silently resolving them.
4. **Kenyan Legal Research Agent** — identifies legal issues and retrieves traceable Kenyan legal authorities, distinguishing verified source material from research leads requiring professional confirmation.
5. **Adversarial Review Agent** — challenges unsupported assertions, identifies alternative interpretations and surfaces evidential or legal gaps.

All agent outputs retain internal case-scoped tokens, source references, uncertainty and limitations. Agents do not access the identity-mapping vault. The reconstruction service resolves identities after the applicable checks and before advocate presentation. Agent roles, inputs and outputs are detailed in [Agent Specifications](agents/AGENT-SPECIFICATIONS.md).

## 6. Orchestration, verification and quality control

**Intelligence Orchestrator**
- Receives trusted document-ingested events and starts Stage 1 preliminary assessment.
- Records the advocate's representation decision.
- Enables Stage 2 only after representation acceptance, advocate initiation and privacy-review approval.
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

## 8. Two-stage system flow

~~~mermaid
flowchart TD
    A["Client, authorised staff or approved kiosk uploads document"] --> B["Private HAKI storage and trusted extraction/OCR"]
    B --> C["Identifier detection, contextual risk and pseudonymisation"]
    C --> D["Privacy validation"]
    D -->|Fail| X["Restricted privacy review"]
    D -->|Pass| E["Stage 1: Case Intake and Assessment Agent"]
    E --> F["Source and output checks"]
    F --> G["Server-side identity reconstruction"]
    G --> H["Identity-resolved preliminary brief"]
    H --> I["Advocate representation decision"]
    I -->|Request information| J["Additional intake information"]
    I -->|Decline or refer| K["Retention, deletion or referral workflow"]
    I -->|Accept| L["Dedicated Full Case Processing control"]
    L --> M["Case-scoped pseudonymisation and privacy review"]
    M -->|Correction required| N["Advocate correction and revalidation"]
    N --> M
    M -->|Approved| O["Five Stage 2 analytical agents"]
    O --> P["Verification Engine"]
    P --> Q["Quality Control Engine"]
    Q --> R["Server-side identity reconstruction"]
    R --> S["Identity-resolved Evidence Ledger and advocate workspace"]
~~~

The diagram separates automatic preliminary assessment from advocate-initiated full case processing. Original documents and identity mappings remain inside the trusted HAKI boundary. External analytical processing receives only approved task-scoped pseudonymised content.

## 9. Evidence traceability and versioning

Each candidate evidence entry retains case and source-document identifiers, immutable source version or checksum reference, page/paragraph/passage location, source quotation or extracted-text reference, candidate proposition and classification, origin (extraction, inference, legal authority or advocate annotation), processing versions, verification status, limitations, links to supporting and contradicting entries, and advocate review history. Internal processing records retain case-scoped identity tokens. The authorised advocate-facing ledger resolves those tokens to real names and identities before display. Stage 1 identity reconstruction occurs before the preliminary brief reaches the advocate; Stage 2 identity reconstruction occurs after analysis, verification and quality control.

New documents can change the assessment of existing findings. The system marks affected entries for reassessment and preserves prior versions rather than silently overwriting them.

## 10. Implementation and safety boundaries

Implementation extends the existing HAKI application, database, document storage, upload events, authentication, roles, RLS policies and configured OCR or pseudonymisation services.

The integration preserves existing upload pathways and case/document identifiers, uses additive backward-compatible schema changes, keeps credentials server-side, prevents cross-case access, uses synthetic case material for initial testing, and validates identifier detection and pseudonymisation before external model processing. Platform Status records which components are operational and which remain in development.

A document-ingestion workflow is complete only after an end-to-end synthetic test verifies upload, privacy preparation, agent processing, verification, ledger update and advocate review.

## 11. Intended contribution

HAKI brings digital access, secure custodial access and privacy-conscious legal intelligence together to help grassroots legal-aid organisations extend their reach while protecting the people who rely on them.
