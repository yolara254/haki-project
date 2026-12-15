# HAKI Evidence Intelligence Engine
## Advocate-centred, evidence-grounded legal intelligence

## 1. Purpose

The HAKI Evidence Intelligence Engine is the legal-intelligence layer within HAKI's integrated digital justice platform. It equips authorised advocates with structured ways to examine complex case documents, organise evidence, reconstruct events, identify inconsistencies, research Kenyan law and test preliminary analysis.

Its central design principle is:

> Every material analytical claim should remain connected to the source material that supports, qualifies or contradicts it.

The Engine brings document intelligence, evidence analysis, chronology and contradiction analysis, Kenyan legal research, adversarial review and independent verification into a coordinated advocate workflow.

It operates within HAKI's case environment. It is not a public chatbot or an autonomous legal decision-maker.

## 2. Core analytical capabilities

### 2.1 Document Intelligence

Document Intelligence prepares legal material for structured examination.

Core responsibilities:

- Classify selected documents by type and relevance.
- Extract text from digital documents and OCR output.
- Identify candidate people, organisations, dates, locations, events, references and document structure.
- Preserve document identifiers, versions and page or passage references.
- Identify incomplete, ambiguous or low-confidence extraction.
- Retain the relationship between extracted information and the original document.

Outputs include structured document metadata, extracted text, candidate entities and source-location references. Original documents remain authoritative.

### 2.2 Evidence Analysis and Evidence Ledger

Evidence Analysis organises candidate factual claims and maintains their relationship to source material.

The Evidence Ledger is the shared provenance record for analytical work. It distinguishes:

- **Source content:** information appearing directly in an original document.
- **Extracted information:** text or structured data obtained through document processing.
- **Candidate claim:** a factual proposition identified for examination.
- **Inference:** an interpretation derived from one or more source items.
- **Advocate annotation:** a correction, observation or assessment entered by an authorised professional.
- **External legal authority:** legislation, judicial decisions or other identified legal sources.

Each evidence record should preserve, where applicable:

- Case reference and source-document identifier.
- Document version or immutable source reference.
- Page, paragraph, passage or other location reference.
- Exact quotation or extracted text, subject to secure handling.
- Candidate claim and its relationship to the source.
- Whether the item is direct extraction, inference or advocate annotation.
- Processing method and relevant version information.
- Verification state and unresolved limitations.
- Advocate review and correction history.

A claim may link to multiple supporting, conflicting or qualifying sources. Missing or insufficient support is represented explicitly rather than filled with invented facts.

### 2.3 Chronology Analysis

Chronology Analysis organises source-linked events into a reviewable sequence.

It:

- Extracts candidate dates, times and events from selected material.
- Normalises date formats while retaining the source representation.
- Groups events by case and relevant participants.
- Identifies gaps, overlaps and sequence anomalies.
- Links each event to the source document and passage.
- Distinguishes explicit dates from inferred or approximate dates.

A chronology entry is a reviewable representation of source information, not an independent finding that an event occurred.

### 2.4 Contradiction Analysis

Contradiction Analysis identifies potential inconsistencies across statements, documents and event records.

It examines:

- Differences in dates, times and sequences.
- Variations in descriptions of the same event.
- Conflicting attributions, locations or actions.
- Differences between statements and documentary records.
- Missing information that may affect interpretation.

Each identified issue should present the relevant source passages together, explain the nature of the inconsistency and preserve the context needed for advocate examination.

An inconsistency is an investigative issue, not automatic proof of dishonesty, fabrication or wrongdoing.

### 2.5 Kenyan Legal Research

The Kenyan Legal Research capability supports advocates in locating and examining relevant legal authorities.

It:

- Retrieves legislation and judicial decisions from identified legal sources.
- Records court, date, citation and source references where available.
- Identifies relevant provisions and passages.
- Connects a research proposition to the authority supporting it.
- Distinguishes retrieved legal material from generated explanation.
- Supports checks that cited authorities and quotations correspond to the underlying source.

Legal research outputs are materials for professional examination. Advocates determine the relevance, current validity and application of an authority to the matter.

### 2.6 Adversarial Review

Adversarial Review tests preliminary analysis rather than merely reinforcing it.

It:

- Identifies assumptions and unsupported steps in reasoning.
- Surfaces evidence that may weaken or qualify a proposed argument.
- Presents alternative interpretations of disputed material.
- Identifies missing evidence and questions requiring further investigation.
- Tests whether a conclusion goes beyond what its sources establish.

The purpose is to improve the quality of professional examination, not to generate a predetermined position.

## 3. Supporting services

The analytical capabilities operate through shared services with defined responsibilities.

### Intelligence Orchestrator

The orchestrator coordinates routine analysis through trusted, event-driven processing. A successful document upload through an authorised HAKI workflow creates the ingestion event and starts the standard processing pipeline automatically; an advocate does not need to initiate routine analysis.

Responsibilities:

- Receive trusted document-ingested events from authorised HAKI upload workflows.
- Create the routine ingestion and analysis job automatically; do not wait for an advocate to press an analysis button.
- Confirm document-to-client, request or case association and enforce service-level permissions.
- Select the minimum relevant information for each automatically scheduled task.
- Coordinate processing steps and dependencies.
- Apply model and processing policies.
- Maintain explicit job states and error handling.
- Keep case context isolated.
- Record relevant processing and audit events.

### Verification Engine

The Verification Engine performs independent checks, prioritising deterministic methods where available.

Checks include:

- Comparing quotations with source text.
- Confirming document, page and passage references.
- Validating dates, ordering and arithmetic.
- Checking citation structure and source retrieval.
- Identifying unsupported claims and missing references.

A check is recorded as passed, failed or not completed. Agreement from another language model is not, by itself, independent verification.

### Quality Control Engine

The Quality Control Engine checks whether an analytical task is complete and suitable for advocate review.

It examines:

- Required processing steps and dependencies.
- Presence and integrity of source references.
- Missing citations and unsupported claims.
- Unresolved verification failures.
- Partial extraction and incomplete processing.
- Consistency of the report with the task's defined scope.

Incomplete or failed work is clearly identified and is not presented as a completed result.

### Advocate Review Interface

The Advocate Review Interface brings the analytical work into the professional case workflow.

It presents:

- Source-linked claims and extracted information.
- Document references and relevant passages.
- Draft chronologies and potential contradictions.
- Legal research results and authority references.
- Adversarial review findings.
- Verification outcomes, uncertainty and unresolved issues.

Advocates can correct, annotate, challenge, reject and decide whether to use the material. Review decisions remain attributable to the responsible professional.

## 4. End-to-end processing pipeline

The Engine coordinates its capabilities through a controlled sequence:

1. **Upload event:** a client or authorised user submits a document through an existing HAKI upload workflow. A trusted server-side document-ingested event starts routine processing automatically.
2. **Registration and association:** the system registers the upload and checks its relationship to the client, intake request or case. Unresolved associations are held in a restricted queue; the system must not guess.
3. **File validation:** the service checks file integrity, permitted type, size and processing eligibility.
4. **Trusted extraction:** digital text is extracted and OCR is used for scanned material where an approved service is configured. Source page and passage references are preserved.
5. **Privacy preparation:** direct identifiers and contextual risks are assessed; task-scoped pseudonymised material is prepared and identity mappings remain separately protected.
6. **Automatic orchestration:** the orchestrator schedules relevant analytical jobs without an advocate initiating routine analysis.
7. **Document intelligence:** documents are classified and candidate information is extracted with source references.
8. **Evidence organisation:** candidate claims are added to the Evidence Ledger and linked to supporting, conflicting or qualifying sources.
9. **Specialist analysis:** chronology, contradiction analysis, Kenyan legal research and adversarial review are scheduled according to available material and dependencies.
10. **Verification and quality control:** independent checks examine source references, quotations, dates, completeness and unresolved issues.
11. **Advocate review:** results and processing status appear in the authorised case workspace. The advocate examines source material, corrects or rejects findings and decides how any material may be used.
12. **Audit and lifecycle management:** processing, corrections and review events are recorded, and information is handled under applicable retention and deletion controls.

An advocate may request additional targeted analysis after reviewing the automatically generated material. That optional follow-up does not replace or delay the upload-triggered routine pipeline.

A failed permission check stops the operation. Missing sources, incomplete extraction and failed verification are represented in the task result. Re-identification is a separately authorised server-side operation and is not an automatic step in analytical processing.

## 5. Information and trust boundaries

The Engine works with distinct information classes:

| Information class | Role in the workflow |
|---|---|
| Original case documents | Authoritative source material |
| Extracted text and OCR output | Searchable representation of source documents |
| Pseudonymised processing material | Task-specific information used for analytical processing |
| Identity mapping | Separately protected relationship between tokens and actual identities |
| Evidence records | Source-linked candidate claims and provenance information |
| Analytical outputs | Draft analysis, timelines, research and review material |
| Verification and audit records | Checks performed, task state and significant actions |

The following controls apply throughout the pipeline:

- Role- and case-based authorisation at server and data layers.
- Case-isolated processing and retrieval.
- Pseudonymisation before authorised model processing where applicable.
- No identity mapping in ordinary model inputs.
- Server-side management of model credentials and privileged keys.
- Private document storage and controlled document access.
- Restricted logging that avoids unnecessary sensitive case content.
- Defined retention and deletion for source copies, extracted text, intermediate artefacts and outputs.
- Protection against prompt injection and malicious instructions embedded in uploaded documents.

## 6. Failure handling and quality states

The Engine must make the state of analytical work clear to the advocate.

| State | Meaning |
|---|---|
| Pending | The task has been accepted and is awaiting processing. |
| Processing | Required analytical steps are underway. |
| Completed | Required steps and applicable quality checks have completed. |
| Completed with issues | An output is available, with limitations or unresolved issues clearly identified. |
| Failed | The task could not be completed. |
| Verification failed | One or more required checks did not pass. |
| Permission denied | The user is not authorised to perform the requested operation. |

A completed state does not mean that an advocate has approved the analysis or that its legal conclusions are correct. It means the defined processing workflow has reached its completion criteria. Professional review remains essential.

## 7. Evaluation framework

Each capability is evaluated against its specific task and source material.

| Capability | Evaluation focus |
|---|---|
| Document Intelligence | Extraction fidelity, classification quality, OCR performance and source-location accuracy |
| Pseudonymisation | Identifier detection, replacement accuracy, token consistency and contextual identification risk |
| Evidence Analysis | Claim accuracy, source attribution, unsupported assertions and treatment of conflicting evidence |
| Chronology Analysis | Date extraction, event ordering, inferred-date handling and source traceability |
| Contradiction Analysis | Relevant inconsistency detection, false positives and quality of supporting passages |
| Kenyan Legal Research | Authority relevance, citation accuracy, source retrieval and quotation fidelity |
| Adversarial Review | Identification of assumptions, alternative interpretations and unsupported conclusions |
| Verification Engine | Detection of incorrect quotations, missing sources, citation errors and failed checks |
| Quality Control | Completeness, traceability and correct handling of partial or failed tasks |
| Advocate Review Interface | Usability, correction patterns, review quality and professional usefulness |

Early development and controlled evaluation use synthetic case material. Evaluation should involve practising advocates and document performance, errors, limitations and resulting improvements.

## 8. Development and implementation

The Evidence Intelligence Engine is being developed as part of HAKI's wider legal-intelligence workstream. Its capabilities are organised around the architecture described here and in the [HAKI Reference Architecture](../HAKI-REFERENCE-ARCHITECTURE.md).

Implementation follows the technical integration principles of the HAKI platform:

- Preserve the existing application, database, authentication model, role permissions, row-level security and private document storage.
- Reuse existing case and document identifiers wherever appropriate.
- Integrate through controlled, backward-compatible interfaces.
- Keep original case records authoritative.
- Enforce case isolation and server-side authorisation.
- Keep identity mappings separate from processing material.
- Preserve source references throughout extraction and analysis.
- Make failures and incomplete results visible.
- Maintain appropriate audit, retention and deletion controls.

The current implementation status of the legal-intelligence capabilities is maintained in [Platform Status](../PLATFORM-STATUS.md).

## 9. Professional and ethical boundaries

The Evidence Intelligence Engine supports authorised legal professionals. Its outputs are materials for review, not autonomous legal decisions.

The Engine does not independently determine:

- Guilt, innocence or criminal responsibility.
- Whether a person should be arrested, detained or released.
- Bail, sentencing or other judicial outcomes.
- Legal eligibility or entitlement to representation.
- Final legal advice, strategy or professional conclusions.

Advocates remain responsible for examining sources, applying legal judgement and deciding whether and how analytical material is used. Original documents and authoritative legal sources remain the basis for professional assessment.

## 10. Relationship to the HAKI documentation

- [HAKI Reference Architecture](../HAKI-REFERENCE-ARCHITECTURE.md) — system layers, components and trust boundaries.
- [Privacy-Preserving AI](../PRIVACY-PRESERVING-AI.md) — pseudonymisation, identity separation and secure processing.
- [Responsible AI Principles](../RESPONSIBLE-AI-PRINCIPLES.md) — human agency, evidence integrity and governance.
- [Technical Roadmap](../TECHNICAL-ROADMAP.md) — development workstreams and sequencing.
- [Platform Status](../PLATFORM-STATUS.md) — current implementation status.

The Evidence Intelligence Engine is the point at which HAKI's digital case environment, privacy architecture and advocate-centred legal intelligence come together.
