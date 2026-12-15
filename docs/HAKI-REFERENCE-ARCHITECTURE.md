# HAKI reference architecture
## Integrated digital justice and legal intelligence infrastructure

## 1. Architectural purpose

HAKI is designed as one integrated digital justice and legal intelligence platform. It connects people seeking legal assistance with advocates and provides a shared case-management environment in which authorised professionals can manage matters and, as the relevant capabilities are developed and validated, use privacy-preserving AI tools to examine complex case information.

The architecture addresses two connected needs:

- People need accessible, structured pathways to legal assistance and case communication.
- Advocates need secure, reliable ways to organise, examine, research and verify complex case information.

The legal-intelligence layer is intended for authorised legal professionals only. It is not a separate client-facing AI adviser. It should operate within the advocate's permitted workflow and only process information that the advocate is authorised to access.

This document describes the intended reference architecture. It does not assert that every component is implemented or production-ready. See [Platform Status](PLATFORM-STATUS.md) for the distinction between operational capabilities, work in development and proposed components.

## 2. Architecture principles

1. **One connected platform:** client access, case management and advocate intelligence share a governed case environment.
2. **Least privilege:** users and services receive only the access required for an authorised role, case and task.
3. **Evidence before inference:** analytical claims should remain traceable to source material.
4. **Originals remain authoritative:** AI-derived text and analysis do not replace original documents.
5. **Privacy throughout the lifecycle:** minimise, protect and govern information from intake through processing, review, retention and deletion.
6. **Human agency:** AI supports professional work; advocates retain responsibility for legal judgement and decisions.
7. **Fail safely:** incomplete, failed or unverified processing must be visible and must not silently appear as a complete result.
8. **Modular and adaptable:** components should be separable, documented and replaceable without weakening the platform's security boundaries.

## 3. Three connected architecture layers

### Layer A — Digital Justice Infrastructure

This layer supports the person seeking assistance, the assigned advocate and authorised administrators.

**Person seeking legal assistance**
- Registration and authentication.
- Legal-assistance request and intake.
- Submission of relevant case information and documents.
- Access to permitted case updates and communication workflows.

**Advocate**
- Access to assigned matters.
- Review of case records and original documents.
- Case notes and case activity workflows.
- Access to authorised legal-intelligence tools as those capabilities become available.

**Authorised administrator**
- Case allocation and operational oversight.
- Management of permitted workflows.
- Access limited by administrative responsibilities and policy.

The existing HAKI case platform is the shared system connecting these workflows. The intelligence layer should reuse existing case and document references where possible rather than creating a parallel case-management product.

### Layer B — Legal Intelligence Infrastructure

This layer is being designed to help authorised advocates inspect and organise case material. It is not intended to make legal determinations.

#### Proposed HAKI Evidence Intelligence Engine

**1. Document Intelligence Agent**
- Classifies selected documents.
- Extracts text from digital documents and OCR output.
- Identifies candidate entities, dates, events, references and document structure.
- Retains links to source document and page or passage where available.
- Flags low-confidence or incomplete extraction for review.

**2. Evidence Analyst Agent**
- Converts extracted information into candidate factual claims.
- Links each claim to one or more source references.
- Distinguishes direct source content from inference or interpretation.
- Records missing, conflicting or insufficient support rather than inventing evidence.

**3. Chronology and Contradiction Agent**
- Organises source-linked events into a draft chronology.
- Identifies potential date, sequence, attribution or account inconsistencies.
- Presents the relevant source passages together for advocate comparison.
- Treats inconsistencies as questions for investigation, not proof of dishonesty or wrongdoing.

**4. Kenyan Legal Research Agent**
- Searches approved or appropriately identified legal sources.
- Retrieves legislation and judicial authorities relevant to a defined research question.
- Records source, court, date, citation and relevant passage where available.
- Distinguishes retrieved authority from model-generated explanation.
- Flags authority or citation details that cannot be independently verified.

**5. Adversarial Review Agent**
- Challenges preliminary analysis.
- Identifies alternative interpretations, evidentiary gaps and assumptions.
- Tests whether conclusions overstate what the sources establish.
- Highlights issues requiring professional judgement.

The five agents are proposed analytical roles, not a claim that five independent deployed agents currently exist. The design should avoid unnecessary agent proliferation and should use deterministic code for checks that do not require language-model reasoning.

#### Supporting non-LLM services

**Intelligence Orchestrator**
- Receives an authorised advocate request.
- Confirms case and task permissions before processing.
- Selects the minimum relevant documents and information.
- Coordinates tasks and dependencies.
- Applies model and processing policies.
- Records job state and relevant audit events.
- Prevents one case's context from entering another case's workflow.

**Verification Engine**
- Checks dates, arithmetic, quotations, citation formats and source references where deterministic checks are possible.
- Confirms that cited documents and page or passage references exist.
- Compares extracted quotations with source text.
- Reports checks that fail or cannot be completed.
- Does not treat another model's agreement as independent verification.

**Quality Control Engine**
- Checks whether required analysis steps completed.
- Identifies missing citations, unsupported claims and unresolved verification results.
- Ensures incomplete or failed tasks are clearly labelled.
- Prevents outputs from being presented as complete when required checks have failed.

**Advocate-facing report and review interface**
- Presents evidence-linked claims, draft chronologies, potential contradictions, legal research and verification results.
- Makes uncertainty and missing information visible.
- Allows advocates to correct, reject, annotate and approve material for their own use.
- Records review decisions without silently overwriting source information.

### Layer C — Trust and Privacy Infrastructure

This layer governs both the digital justice and legal-intelligence layers.

**Identity and access**
- Role-based and case-level authorisation.
- Server-side permission checks for every sensitive operation.
- Separation of administrative, advocate and client capabilities.
- No reliance on user-editable profile metadata as the sole basis for authorisation.

**Privacy-preserving preparation**
- Purpose-specific document selection.
- Data minimisation.
- Identifier detection and task-scoped pseudonymisation where appropriate.
- Separate protection of identity-to-token mappings.
- Assessment of contextual re-identification risk.
- Original source documents retained as the authoritative reference.

**Secure processing**
- Server-side model access and secret management.
- No model credentials or privileged service keys in client-side code.
- Case-isolated processing and retrieval.
- Restricted logging that avoids unnecessary sensitive content.
- Controlled storage and retention of intermediate artefacts.

**Accountability**
- Records of authorised access, processing jobs and significant system actions.
- Traceability from analytical output to source and processing task.
- Review and correction workflows.
- Defined retention, deletion, backup and incident-response controls.

Pseudonymisation is not anonymisation. It reduces exposure of direct identifiers but cannot eliminate re-identification risk from contextual details or separately held mappings.

## 4. End-to-end conceptual workflow

1. A person submits a legal-assistance request through HAKI.
2. The matter is reviewed and, where appropriate, assigned to an advocate.
3. The advocate accesses the case and its documents under existing permissions.
4. The advocate selects a defined analytical task and the minimum relevant source material.
5. The server-side orchestrator checks authorisation and applies the relevant privacy preparation.
6. Document intelligence extracts candidate information while preserving source references.
7. Analytical components create draft claims, timelines, potential contradictions or research results.
8. The verification and quality-control services check the outputs and identify unresolved issues.
9. The advocate reviews results against original documents, corrects or rejects them and decides whether and how to use them.
10. Relevant processing and review events are recorded under the platform's governance rules.

A failed permission check, missing source, incomplete extraction or failed verification must result in a clear failure or warning state, not a silently incomplete report.

## 5. Conceptual architecture diagram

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

    subgraph LI["Layer B — Legal Intelligence Infrastructure (in development / proposed)"]
        REQUEST["Advocate-authorised analytical task"]
        ORCH["Intelligence orchestrator"]
        PREP["Document selection, validation and privacy preparation"]
        DOCINT["Document Intelligence"]
        EVIDENCE["Evidence Analyst and Evidence Ledger"]
        ANALYTICS["Chronology, Contradiction and Legal Research"]
        ADVERSARIAL["Adversarial Review"]
        VERIFY["Independent Verification Engine"]
        QC["Quality Control Engine"]
        REPORT["Evidence-linked draft intelligence report"]
        REQUEST --> ORCH --> PREP --> DOCINT --> EVIDENCE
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
        PSEUDO["Task-scoped pseudonymisation and minimisation"]
        AUDIT["Auditability, retention and deletion governance"]
        POLICY -.-> AUTH
        POLICY -.-> ORCH
        PSEUDO -.-> PREP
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

    KIOSK["Custodial access — feasibility assessment"]
    KIOSK -.-> AUTH
```

## 6. Evidence ledger and source traceability

The evidence ledger is a central design feature. It is intended to preserve the relationship between an analytical claim and the source material from which it was extracted or inferred.

A candidate evidence record should be able to identify:
- Case and source-document reference.
- Document version or immutable source identifier.
- Page, paragraph, passage or other location reference where available.
- Exact source quotation or extracted text, subject to secure handling.
- The claim or structured fact associated with that source.
- Whether the item is direct extraction, inference, advocate annotation or external legal authority.
- Extraction method and processing version.
- Verification status and unresolved limitations.
- Advocate correction or review history.

A claim supported by multiple sources should link to each source. A claim without adequate support should be marked unsupported or unresolved. Corrections should preserve an appropriate history rather than silently replacing the original source or previous analytical state.

## 7. Security and privacy boundaries

The implementation must be validated against the actual application, database schema, storage configuration and authentication model before any production changes.

Minimum design requirements include:
- Enforce authorisation on the server and at the data layer.
- Apply row-level security to exposed case and intelligence records.
- Reuse existing case and document identifiers where appropriate; do not create a parallel case authority.
- Keep private documents in private storage and use controlled access.
- Keep model credentials and privileged keys server-side.
- Do not send identity mappings or unnecessary personal information to models.
- Prevent cross-case retrieval and context leakage.
- Treat document contents as untrusted input and defend against prompt injection.
- Avoid logging raw case text, credentials or identity mappings.
- Define retention and deletion rules for source copies, extracted text, embeddings, intermediate outputs and reports.
- Test unauthorised access, cross-case isolation, failed jobs and partial results using synthetic data before any live-case use.

## 8. Implementation boundaries

The reference architecture is a development direction, not a description of a completed product. Implementation should proceed incrementally and preserve the existing HAKI application.

Before changes are made:
1. Audit the actual application, database schema, storage, authentication, roles and row-level security.
2. Confirm the existing document-processing and pseudonymisation capabilities and their real status.
3. Map proposed intelligence records to existing case and document identifiers.
4. Define the threat model, data-protection requirements and retention rules.
5. Test the design with synthetic case material and authorised advocate feedback.

Any schema or application changes should be additive, backward-compatible and separately reviewed. Existing production workflows, roles, policies and source records must not be weakened or replaced as part of introducing the intelligence layer.

## 9. Custodial access

YOLARA is assessing a controlled kiosk model focused on Nairobi Industrial Area Prison. This is a feasibility and institutional-engagement workstream. The assessment considers device lockdown, session isolation, secure document scanning, confidentiality, accessibility, connectivity, maintenance and institutional procedures. It is not an operational prison service or an approved prison-wide deployment.

## 10. Intended contribution

HAKI's longer-term ambition is to develop and document an approach to legal intelligence that combines access to justice, privacy-preserving processing, evidence traceability and professional accountability. Where safe and appropriately licensed, reusable specifications, evaluation methods and technical components may be made available for other public-interest technologists and legal-aid organisations to inspect and adapt.
