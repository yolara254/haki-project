# HAKI reference architecture
## Integrated digital justice infrastructure

## 1. Architectural purpose

HAKI is designed as one integrated digital justice platform addressing a connected access-to-justice problem: people need practical ways to reach legal assistance, including in custodial environments, while advocates need secure tools to manage matters and work effectively with complex case information.

The architecture brings together three capabilities:

1. **Digital access to legal assistance** — the online route for requesting and managing legal assistance.
2. **Custodial access infrastructure** — controlled kiosks that are being assessed as a physical access channel into the same HAKI platform for people in prison.
3. **Advocate legal intelligence** — privacy-conscious, evidence-grounded AI capabilities in development to support authorised professional analysis.

These are not separate applications. The kiosk is an access channel into the shared digital justice platform; advocate intelligence operates within the same authorised case environment. The platform is supported by cross-cutting trust, privacy and security controls.

This document describes the intended reference architecture. It does not assert that every component is implemented or production-ready. See [Platform Status](PLATFORM-STATUS.md) for the distinction between operational capabilities, work in development and proposed components.

## 2. Architecture principles

1. **Access to justice is the purpose:** technology should help people reach legal assistance and strengthen the work that follows.
2. **One connected platform:** online access, custodial access, case management and advocate intelligence share a governed case environment.
3. **Kiosk as an access channel:** a custodial kiosk should connect to the existing HAKI service, not create a parallel prison application or legal service.
4. **Least privilege:** users and services receive only the access required for an authorised role, case and task.
5. **Evidence before inference:** analytical claims should remain traceable to source material.
6. **Originals remain authoritative:** AI-derived text and analysis do not replace original documents.
7. **Privacy throughout the lifecycle:** protect information from intake and kiosk sessions through processing, review, retention and deletion.
8. **Human agency:** AI supports professional work; advocates retain responsibility for legal judgement and decisions.
9. **Fail safely:** incomplete, failed or unverified processing must be visible and must not silently appear as a complete result.
10. **Modular and adaptable:** components should be separable, documented and replaceable without weakening security boundaries.

## 3. Three connected capabilities

### Capability A — Digital access to legal assistance

This capability supports people seeking assistance, assigned advocates and authorised administrators.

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

### Capability B — Custodial access infrastructure

The custodial kiosk is a proposed physical access point into the same HAKI legal-assistance platform. It addresses the practical reality that people in prison may not have personal devices or unrestricted internet access.

YOLARA's feasibility work focuses on Nairobi Industrial Area Prison. The proposed user journey is:

1. A person accesses the restricted HAKI interface at an authorised kiosk.
2. They submit a legal-assistance request or use the permitted case workflow.
3. Where authorised, they scan relevant documents through a connected scanner.
4. The request and documents enter HAKI's existing case-management workflow.
5. An authorised advocate reviews the information and determines the appropriate legal response.
6. The user session ends and the kiosk clears authenticated access and session data before another person uses the device.

The exact access, identity-verification, supervision and communication procedures must be agreed with the relevant prison authorities.

**Proposed technical components and design targets**
- Managed Windows 11 Pro kiosk device configured for restricted use.
- Touchscreen interface and locked-down browser limited to the HAKI service.
- Restricted application and operating-system functions, including controls over downloads, printing and developer tools as appropriate.
- Epson WorkForce DS-530 II identified as the document-scanner target.
- A local .NET 8 Windows Scanner Bridge service to support controlled communication between the kiosk and scanner workflow.
- Session isolation, inactivity warning and termination, sign-out, storage cleanup and redirect to the entry point.
- Network, power protection, maintenance and technical-support arrangements.

These are architecture and hardware design targets, not a claim that all components are installed, institutionally approved or operating inside a prison.

**Custodial privacy and security requirements**
- Prevent one user from accessing another user's account, documents or session data.
- Restrict the device to the authorised HAKI workflow.
- Protect scanned documents in transit and at rest.
- End authenticated access and clear local session data after timeout or exit.
- Consider screen visibility, physical layout and the risk of unauthorised observation.
- Agree access, supervision, confidentiality and escalation procedures with the institution.
- Define data-protection responsibilities, retention, deletion and incident response.

A kiosk is not automatically confidential simply because its browser is locked down. Physical conditions, institutional rules and the way people use the device must be assessed alongside software and hardware controls.

**Current status:** feasibility and institutional engagement focused on Nairobi Industrial Area Prison. It is not an operational prison service, completed pilot or approved prison-wide deployment.

### Capability C — Advocate legal intelligence

This capability is being designed to help authorised advocates inspect and organise case material. It is not intended to make legal determinations or provide autonomous advice to clients.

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
- Presents relevant source passages together for advocate comparison.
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

The five agents are proposed analytical roles, not a claim that five independent deployed agents currently exist. Deterministic code should handle checks that do not require language-model reasoning.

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

## 4. Shared end-to-end workflow

1. A person seeks legal assistance through HAKI's online service or, where authorised and available, a custodial kiosk.
2. The request and permitted documents enter the shared HAKI case-management environment.
3. The matter is reviewed and, where appropriate, assigned to an advocate.
4. The advocate accesses the case and its documents under existing permissions.
5. As legal-intelligence capabilities become available, the advocate selects a defined analytical task and minimum relevant source material.
6. The server-side orchestrator checks authorisation and applies relevant privacy preparation.
7. Analytical components create draft claims, timelines, potential contradictions or research results.
8. Verification and quality-control services check outputs and identify unresolved issues.
9. The advocate reviews results against original documents, corrects or rejects them and decides whether and how to use them.
10. Relevant processing and review events are recorded under the platform's governance rules.

A failed permission check, missing source, incomplete extraction or failed verification must result in a clear failure or warning state, not a silently incomplete report.

## 5. Conceptual architecture diagram

```mermaid
flowchart TB
    subgraph ACCESS["Access to justice"]
        ONLINE["Online HAKI access"]
        KIOSK["Custodial kiosk access — feasibility"]
    end

    subgraph DJ["Shared digital justice infrastructure"]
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

    subgraph LI["Advocate legal intelligence — in development / proposed"]
        REQUEST["Advocate-authorised analytical task"]
        ORCH["Intelligence orchestrator"]
        PREP["Document selection and privacy preparation"]
        DOCINT["Document Intelligence"]
        EVIDENCE["Evidence Analyst and Evidence Ledger"]
        ANALYTICS["Chronology, Contradiction and Legal Research"]
        ADVERSARIAL["Adversarial Review"]
        VERIFY["Independent Verification"]
        QC["Quality Control"]
        REPORT["Evidence-linked draft report"]
        REQUEST --> ORCH --> PREP --> DOCINT --> EVIDENCE
        EVIDENCE --> ANALYTICS --> ADVERSARIAL
        ADVERSARIAL --> VERIFY --> QC --> REPORT
    end

    subgraph TRUST["Trust, privacy and security across all capabilities"]
        POLICY["Purpose limitation and least privilege"]
        PSEUDO["Task-scoped pseudonymisation and minimisation"]
        KSEC["Kiosk lockdown and session isolation"]
        AUDIT["Auditability, retention and deletion governance"]
    end

    ONLINE --> AUTH
    KIOSK --> AUTH
    DOCS --> REQUEST
    WORKSPACE --> REQUEST
    REPORT --> WORKSPACE
    POLICY -.-> AUTH
    POLICY -.-> ORCH
    PSEUDO -.-> PREP
    KSEC -.-> KIOSK
    AUDIT -.-> CASES
    AUDIT -.-> ORCH
```

## 6. Evidence ledger and source traceability

The evidence ledger is intended to preserve the relationship between an analytical claim and the source material from which it was extracted or inferred.

A candidate evidence record should identify:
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

The implementation must be validated against the actual application, database schema, storage configuration and authentication model before production changes.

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
- Test unauthorised access, cross-case isolation, failed jobs and partial results using synthetic data before live-case use.
- Assess physical privacy and institutional procedures as part of kiosk security, not as an afterthought.

## 8. Implementation boundaries

The reference architecture is a development direction, not a description of a completed product. Implementation should preserve the existing HAKI application.

Before changes are made:
1. Audit the actual application, database schema, storage, authentication, roles and row-level security.
2. Confirm the existing document-processing, kiosk and pseudonymisation capabilities and their real status.
3. Map proposed intelligence records to existing case and document identifiers.
4. Define the threat model, data-protection requirements and retention rules.
5. Validate the kiosk user journey and operating model with relevant institutional stakeholders.
6. Test the design with synthetic case material and controlled kiosk scenarios.

Any schema or application changes should be additive, backward-compatible and separately reviewed. Existing production workflows, roles, policies and source records must not be weakened or replaced.

## 9. Intended contribution

HAKI's longer-term ambition is to document an integrated approach to digital access to justice, secure custodial access and evidence-grounded legal intelligence. Where safe and appropriately licensed, reusable specifications, evaluation methods and technical components may be made available for other public-interest technologists and legal-aid organisations to inspect and adapt.
