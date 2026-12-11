# HAKI reference architecture

## Overview

HAKI brings together digital legal assistance and case management with the development of privacy-conscious AI capabilities for document-intensive legal workflows. The architecture is organised around controlled access to case information, protection of original documents, professional review and accountable use.

The digital platform supports client-facing legal-assistance workflows, advocate case management and authorised administrative operations. AI-assisted document intelligence is being developed to support legal professionals with document review and case analysis.

## Architecture components

### 1. Digital legal-assistance platform

The platform provides:
- Client registration and legal-assistance requests.
- Case records, timelines and case-related updates.
- Private case-document handling.
- Advocate workspaces for assigned matters.
- Administrative case assignment and operational oversight.

Access to case information is controlled according to user roles and case-level permissions.

### 2. Document handling

Authorised users select case documents for review. Document handling includes validation and preservation of the original source material. Scanned documents may require optical character recognition (OCR) to make their text machine-readable.

### 3. Privacy-preserving preparation — in development

The privacy layer being developed includes detection of identifying information, pseudonymisation and minimisation of information before authorised AI processing.

Pseudonymisation reduces exposure of direct identifiers; it is not anonymisation. Contextual details and separately held mappings may still permit re-identification. Original documents remain the source material against which extracted information must be checked.

### 4. AI-assisted document intelligence — in development

The AI development direction includes task-specific support for:
- Reading and reviewing legal documents.
- Extracting and structuring relevant case information.
- Organising information and preparing draft summaries.
- Supporting case analysis for professional review.

AI outputs are assistive material. They do not make legal decisions or replace an advocate's professional judgement.

### 5. Human review and legal workflow

An advocate reviews AI-supported material against the original documents, corrects or rejects inaccurate outputs, and independently decides whether and how any information may be used in the legal matter. The advocate remains responsible for legal advice and decisions.

### 6. Governance and safeguards

HAKI's architecture incorporates the following privacy and accountability considerations:
- Role-based and case-appropriate access.
- Confidential handling of case documents.
- Data minimisation and controlled processing.
- Traceability to source material.
- Records of access and processing.
- Retention and deletion practices aligned with approved requirements.

## Conceptual architecture flow

```mermaid
flowchart TB
    subgraph USERS["People and authorised roles"]
        CLIENT["Client or person seeking legal assistance"]
        ADVOCATE["Assigned advocate"]
        ADMIN["Authorised administrator"]
    end

    subgraph PLATFORM["Digital legal-assistance and case-management platform"]
        ACCESS["Authentication and controlled access"]
        CASES["Legal-assistance requests and case records"]
        DOCS["Private case documents and case timelines"]
        WORKSPACE["Advocate workspace and case workflows"]
        OPS["Administrative assignment and oversight"]
        ACCESS --> CASES --> DOCS
        CASES --> WORKSPACE
        CASES --> OPS
    end

    subgraph AI["AI-assisted document workflow — in development"]
        SELECT["Authorised document selection"]
        VALIDATE["Document validation"]
        OCR["OCR and text extraction"]
        IDENTIFY["Identifier detection"]
        PSEUDO["Pseudonymisation and data minimisation"]
        ANALYSE["AI-assisted extraction and case analysis"]
        OUTPUT["Structured draft information"]
        SELECT --> VALIDATE --> OCR --> IDENTIFY --> PSEUDO --> ANALYSE --> OUTPUT
    end

    subgraph HUMAN["Human review and accountability"]
        REVIEW["Advocate checks output against original documents"]
        DECISION{"Is the information accurate and relevant?"}
        CORRECT["Correct or reject output"]
        USE["Advocate decides whether and how to use it"]
        REVIEW --> DECISION
        DECISION -- "No" --> CORRECT
        CORRECT --> REVIEW
        DECISION -- "Yes" --> USE
    end

    CLIENT --> ACCESS
    ADVOCATE --> ACCESS
    ADMIN --> ACCESS
    DOCS --> SELECT
    OUTPUT --> REVIEW
    USE --> WORKSPACE

    SAFEGUARDS["Privacy, confidentiality, access controls and auditability"]
    SAFEGUARDS -.-> ACCESS
    SAFEGUARDS -.-> DOCS
    SAFEGUARDS -.-> PSEUDO
    SAFEGUARDS -.-> ANALYSE
    SAFEGUARDS -.-> REVIEW

    KIOSK["Custodial kiosk access — feasibility assessment"]
    KIOSK -.-> ACCESS
```

## Human oversight and privacy

Advocates verify source material, assess AI-supported information and decide what action to take. AI-generated or extracted material is reviewed against original case documents before it is relied upon in legal work.

Sensitive case information is handled with confidentiality, controlled access and appropriate data-protection safeguards. Pseudonymisation is a risk-reduction measure, not a guarantee that information cannot be re-identified.

## Custodial access

YOLARA is assessing the feasibility of a controlled kiosk model focused on **Nairobi Industrial Area Prison**. The assessment covers restricted sessions, secure session teardown, document scanning, device hardening, confidentiality, accessibility, network availability, maintenance, institutional procedures and data-protection requirements. Any testing or implementation will proceed in line with institutional engagement, approvals and agreed procedures.
