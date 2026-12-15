# HAKI reference architecture
## Privacy-preserving digital justice and legal intelligence infrastructure

## 1. Architectural purpose

HAKI connects digital access to legal assistance with the information infrastructure advocates need to work through complex criminal case material. Its architecture brings together three connected layers:

1. **Digital Justice Infrastructure** — connects people seeking legal assistance with advocates and supports case intake, document handling and case management.
2. **Legal Intelligence Infrastructure** — equips authorised advocates with tools to examine, organise, research, compare and verify case information.
3. **Trust and Privacy Infrastructure** — governs identity, access, pseudonymisation, information processing, evidence traceability and accountability across the platform.

These are not separate products. They operate as connected parts of one platform, sharing a governed case environment while maintaining clear boundaries around sensitive information and professional responsibilities.

The legal-intelligence environment is for authorised legal professionals. It operates within the advocate's permitted case workflow and processes only information the advocate is authorised to access. It is not a public chatbot or an autonomous legal-advice service for clients.

This document describes the system architecture and its component responsibilities. The implementation status of individual capabilities is recorded separately in [Platform Status](PLATFORM-STATUS.md).

## 2. Architecture principles

1. **One connected platform:** digital access, case management and advocate intelligence work within a shared, governed environment.
2. **Least privilege:** users and services receive only the access required for an authorised role, case and task.
3. **Pseudonymisation by design:** direct identifiers are separated from case information used in authorised analytical processing.
4. **Evidence before inference:** analytical claims remain connected to the source material that supports them.
5. **Originals remain authoritative:** extracted text and AI-supported analysis do not replace original documents.
6. **Privacy throughout the lifecycle:** information is protected from intake through preparation, processing, review, retention and deletion.
7. **Human agency:** AI supports professional work; advocates retain responsibility for legal judgement and decisions.
8. **Fail safely:** incomplete, failed or unverified processing is visible and cannot silently appear as a complete result.
9. **Modular architecture:** components have defined responsibilities and can be maintained or replaced without weakening security boundaries.

## 3. Layer A — Digital Justice Infrastructure

This layer provides the digital pathway between a person seeking legal assistance, the advocate handling the matter and authorised administrators.

### Person seeking legal assistance

- Registration and authentication.
- Legal-assistance request and structured intake.
- Submission of relevant case information and supporting documents.
- Access to permitted case updates and communication workflows.

### Advocate

- Access to assigned matters.
- Review of case records and original documents.
- Case notes and case activity workflows.
- Use of authorised legal-intelligence tools within the advocate's permitted case workflow.

### Authorised administrator

- Case allocation and operational oversight.
- Management of permitted workflows.
- Access limited by administrative responsibilities and policy.

The HAKI case platform is the shared environment connecting these workflows. Legal-intelligence services use authorised case and document references from this environment rather than creating a parallel case-management authority.

## 4. Layer B — Legal Intelligence Infrastructure

The legal-intelligence layer equips authorised advocates to examine case material systematically. It combines document intelligence, evidence analysis, chronology and contradiction analysis, legal research, adversarial review and verification.

### HAKI Evidence Intelligence Engine

The Evidence Intelligence Engine organises specialist analytical responsibilities around a shared evidence record and a controlled processing workflow.

#### 4.1 Document Intelligence

- Classifies selected documents.
- Extracts text from digital documents and OCR output.
- Identifies candidate entities, dates, events, references and document structure.
- Retains links to source documents and page or passage locations where available.
- Flags low-confidence, ambiguous or incomplete extraction for review.

#### 4.2 Evidence Analysis and Evidence Ledger

- Converts extracted information into candidate factual claims.
- Links each claim to one or more identifiable source references.
- Distinguishes direct source content from inference, interpretation and advocate annotation.
- Records missing, conflicting or insufficient support rather than filling gaps with invented information.
- Preserves the relationship between the claim, its source and its verification history.

#### 4.3 Chronology and Contradiction Analysis

- Organises source-linked events into reviewable timelines.
- Identifies potential date, sequence, attribution or account inconsistencies.
- Presents relevant source passages together for advocate comparison.
- Treats inconsistencies as matters for investigation, not proof of dishonesty or wrongdoing.

#### 4.4 Kenyan Legal Research

- Searches approved or appropriately identified legal sources.
- Retrieves legislation and judicial authorities relevant to a defined research question.
- Records source, court, date, citation and relevant passage where available.
- Distinguishes retrieved authority from model-generated explanation.
- Flags authority or citation details that cannot be independently verified.

#### 4.5 Adversarial Review

- Challenges preliminary analysis.
- Identifies alternative interpretations, evidentiary gaps and assumptions.
- Tests whether conclusions overstate what the sources establish.
- Highlights issues requiring professional judgement.

These analytical responsibilities are coordinated functions within the Evidence Intelligence Engine. They do not require a separate autonomous agent for every task. Deterministic code is used for checks that do not require language-model reasoning.

### Supporting services

#### Intelligence Orchestrator

The orchestrator coordinates authorised analytical work.

- Receives an advocate-initiated request.
- Confirms user, case and task permissions before processing.
- Selects the minimum relevant documents and information.
- Coordinates analytical tasks and their dependencies.
- Applies model and processing policies.
- Records job state and relevant audit events.
- Keeps each case's context isolated from other matters.

#### Verification Engine

The verification engine performs independent checks where deterministic methods are available.

- Checks dates, arithmetic, quotations, citation formats and source references.
- Confirms that cited documents and page or passage references exist.
- Compares extracted quotations with source text.
- Reports checks that fail or cannot be completed.
- Does not treat agreement from another AI model as independent verification.

#### Quality Control Engine

- Checks whether required analysis steps have completed.
- Identifies missing citations, unsupported claims and unresolved verification results.
- Makes incomplete or failed tasks visible.
- Prevents outputs from being presented as complete when required checks have failed.

#### Advocate Review Interface

- Presents evidence-linked claims, draft chronologies, potential contradictions, legal research and verification results.
- Makes uncertainty, missing information and unresolved checks visible.
- Allows advocates to correct, reject, annotate and approve material for their own use.
- Records review decisions without silently overwriting source information.

## 5. Layer C — Trust and Privacy Infrastructure

Trust and privacy controls govern the digital justice and legal-intelligence layers. They determine who can access information, how identity is separated from case material, what information may be processed and how actions remain accountable.

### 5.1 Identity, pseudonymisation and separation

**Pseudonymisation is a central processing control in HAKI's architecture.** It separates direct identifiers from the case information used in an authorised analytical task.

The process follows a controlled sequence:

1. An authorised advocate selects a case and a defined analytical task.
2. The system confirms that the advocate is permitted to access the case and the selected material.
3. Relevant documents and information are prepared for the task.
4. Direct identifiers are detected and replaced with task-appropriate pseudonymous references, such as `CLIENT_001`.
5. The pseudonymised material is passed into the authorised processing workflow.
6. The relationship between the pseudonymous reference and the person's actual identity remains in a separately protected identity mapping.
7. Re-identification is performed only through an authorised server-side process when required for legitimate legal work.

The identity mapping is not included in ordinary model inputs. Access to it is separately controlled and limited to authorised processes. Original case records remain intact as the authoritative source; pseudonymisation creates a protected processing representation rather than rewriting the original record.

Pseudonymisation is supported by complementary safeguards:

- **Identifier detection:** identify direct identifiers in text and documents before processing.
- **Task-scoped replacement:** use pseudonymous references appropriate to the authorised processing task.
- **Separate identity mapping:** protect the mapping between tokens and actual identities independently from the analytical material.
- **Controlled re-identification:** restrict restoration of identity to authorised server-side workflows.
- **Context minimisation:** limit unnecessary names, locations, relationships and other contextual details in material sent for analysis.
- **Original record preservation:** retain original documents and records for authorised professional review.

### 5.2 Identity and access management

- Role-based and case-level authorisation.
- Server-side permission checks for every sensitive operation.
- Separation of client, advocate, administrative and technical capabilities.
- Database-level access controls, including row-level security where applicable.
- No reliance on user-editable profile metadata as the sole basis for authorisation.
- Explicit authorisation checks before documents, identity mappings or analytical outputs are accessed.

### 5.3 Secure processing

- Server-side model access and secret management.
- No model credentials or privileged service keys in client-side code.
- Case-isolated processing and retrieval.
- Restricted logging that avoids unnecessary sensitive content.
- Controlled storage and retention of extracted text, intermediate artefacts and reports.
- Document contents treated as untrusted input, including protection against embedded prompt instructions.

### 5.4 Accountability and information lifecycle

- Records of authorised access, processing jobs and significant system actions.
- Traceability from analytical output to source material and processing task.
- Review and correction workflows.
- Defined retention, deletion, backup and incident-response controls.
- Governance for source documents, extracted text, pseudonymised material, identity mappings, embeddings and generated reports.

## 6. End-to-end case and intelligence workflow

1. A person submits a legal-assistance request through HAKI.
2. The matter is reviewed and, where appropriate, assigned to an advocate.
3. The advocate accesses the case and its documents under the permissions applicable to that matter.
4. The advocate selects a defined analytical task and the minimum relevant source material.
5. The server-side orchestrator confirms authorisation and initiates the task.
6. The privacy preparation process detects direct identifiers and creates the pseudonymised processing representation. Identity mappings remain separately protected.
7. Document Intelligence extracts candidate information while preserving source references.
8. The Evidence Intelligence Engine organises candidate claims, timelines, potential contradictions or legal research results.
9. Verification and quality-control services check outputs and identify unresolved issues.
10. The advocate reviews the results against original documents, corrects or rejects them and decides whether and how to use them.
11. Relevant processing and review events are recorded under the platform's governance rules.

A failed permission check, missing source, incomplete extraction or failed verification results in a clear failure or warning state. It does not produce a silently incomplete report. Re-identification is a separately authorised operation; it is not an automatic step in every analytical workflow.

## 7. Conceptual architecture diagram

```mermaid
flowchart TB
    subgraph PEOPLE["People and authorised roles"]
        CLIENT["Person seeking legal assistance"]
        ADVOCATE["Assigned advocate"]
        ADMIN["Authorised administrator"]
    end

    subgraph DJ["Layer A — Digital Justice Infrastructure"]
        AUTH["Authentication and access control"]
        INTAKE["Legal-assistance requests and intake"]
        CASES["Shared case-management platform"]
        DOCS["Private case documents and case records"]
        WORKSPACE["Advocate workspace"]
        ADMINOPS["Case allocation and operational oversight"]
        AUTH --> INTAKE --> CASES
        CASES --> DOCS
        CASES --> WORKSPACE
        CASES --> ADMINOPS
    end

    subgraph LI["Layer B — Legal Intelligence Infrastructure"]
        REQUEST["Advocate-authorised analytical task"]
        ORCH["Intelligence orchestrator"]
        PREP["Document selection and task preparation"]
        PSEUDO["Identifier detection and pseudonymisation"]
        DOCINT["Document Intelligence"]
        EVIDENCE["Evidence Analysis and Evidence Ledger"]
        ANALYTICS["Chronology, Contradiction and Legal Research"]
        ADVERSARIAL["Adversarial Review"]
        VERIFY["Verification Engine"]
        QC["Quality Control Engine"]
        REPORT["Evidence-linked draft intelligence report"]
        REQUEST --> ORCH --> PREP --> PSEUDO --> DOCINT --> EVIDENCE
        EVIDENCE --> ANALYTICS --> ADVERSARIAL
        ADVERSARIAL --> VERIFY --> QC --> REPORT
    end

    subgraph HUMAN["Professional review"]
        REVIEW["Advocate checks sources, uncertainty and analysis"]
        ACTION["Advocate decides whether and how to use information"]
        REVIEW --> ACTION
    end

    subgraph TRUST["Layer C — Trust and Privacy Infrastructure"]
        POLICY["Purpose limitation and least privilege"]
        MAP["Separately protected identity mapping"]
        ACCESS["Controlled server-side re-identification"]
        AUDIT["Auditability, retention and deletion governance"]
        POLICY -.-> AUTH
        POLICY -.-> ORCH
        MAP -.-> ACCESS
        ACCESS -.-> WORKSPACE
        AUDIT -.-> CASES
        AUDIT -.-> ORCH
        AUDIT -.-> REPORT
    end

    CLIENT --> AUTH
    ADVOCATE --> AUTH
    ADMIN --> AUTH
    DOCS --> REQUEST
    WORKSPACE --> REQUEST
    REPORT --> REVIEW
    ACTION --> WORKSPACE
    PSEUDO -. "token references" .-> MAP

    KIOSK["Custodial access — feasibility assessment"]
    KIOSK -.-> AUTH
```

## 8. Evidence ledger and source traceability

The evidence ledger preserves the relationship between an analytical claim and the source material from which it was extracted or inferred.

A candidate evidence record identifies, where applicable:

- Case and source-document reference.
- Document version or immutable source identifier.
- Page, paragraph, passage or other location reference.
- Exact source quotation or extracted text, subject to secure handling.
- The claim or structured fact associated with that source.
- Whether the item is direct extraction, inference, advocate annotation or external legal authority.
- Extraction method and processing version.
- Verification status and unresolved limitations.
- Advocate correction or review history.

A claim supported by multiple sources links to each source. A claim without adequate support is marked unsupported or unresolved. Corrections preserve an appropriate history rather than silently replacing the original source or previous analytical state.

## 9. Security and privacy boundaries

The architecture is implemented against the actual application, database schema, storage configuration and authentication model. The following requirements govern implementation and ongoing review:

- Enforce authorisation on the server and at the data layer.
- Apply row-level security to exposed case and intelligence records.
- Reuse existing case and document identifiers where appropriate; do not create a parallel case authority.
- Keep private documents in private storage and use controlled access.
- Keep model credentials and privileged keys server-side.
- Exclude identity mappings and unnecessary personal information from model inputs.
- Prevent cross-case retrieval and context leakage.
- Treat document contents as untrusted input and defend against prompt injection.
- Avoid logging raw case text, credentials or identity mappings.
- Define retention and deletion rules for source copies, extracted text, embeddings, intermediate outputs and reports.
- Test unauthorised access, cross-case isolation, failed jobs and partial results using synthetic data before live-case use.

## 10. Implementation status and boundaries

The digital legal-assistance and case-management platform is operational. HAKI's legal-intelligence capabilities are in development, with document intelligence, OCR, identifier detection, pseudonymisation, structured information extraction and advocate review forming key areas of work. The custodial kiosk model is at the feasibility and institutional-engagement stage.

The architecture defines how these capabilities connect and the controls that govern them. It is not a statement that every analytical component described here is deployed or production-ready. Current implementation status is maintained in [Platform Status](PLATFORM-STATUS.md).

Implementation and changes to the live platform must preserve the existing application and its security boundaries. Work proceeds through:

1. Review of the actual application, database schema, storage, authentication, roles and row-level security.
2. Verification of existing document-processing and pseudonymisation workflows.
3. Mapping of intelligence records to existing case and document identifiers.
4. Definition and review of the threat model, data-protection requirements and retention rules.
5. Testing with synthetic case material and authorised advocate feedback.
6. Controlled release with monitoring, error handling and documented rollback procedures.

Changes should be additive, backward-compatible and separately reviewed. Existing production workflows, roles, policies and source records must not be weakened or replaced when introducing intelligence capabilities.

## 11. Custodial access

YOLARA is assessing a controlled kiosk model focused on Nairobi Industrial Area Prison. The work considers device lockdown, session isolation, secure document scanning, confidentiality, accessibility, connectivity, maintenance and institutional procedures.

The kiosk is an access channel within the wider HAKI architecture. Its feasibility and any implementation are subject to institutional engagement, relevant approvals and agreed procedures. It is not represented as an operational prison service or an approved prison-wide deployment.

## 12. Intended contribution

HAKI brings together access to justice, privacy-preserving information processing, evidence traceability and professional accountability in one digital justice architecture. Its longer-term contribution is to develop and document methods for legal intelligence that can be examined by legal-aid organisations, public-interest technologists and researchers.

Where safe and appropriately licensed, reusable specifications, implementation methods and evaluation approaches may be made available for others to inspect and adapt.
