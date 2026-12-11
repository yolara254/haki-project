# HAKI reference architecture

**Status:** Public conceptual reference architecture

## Overview

HAKI brings together digital legal assistance and case management with the development of privacy-conscious AI capabilities for document-intensive legal workflows. The architecture is organised around controlled access to case information, protection of original documents, professional review and accountable use.

The digital platform supports client-facing legal-assistance workflows, advocate case management and authorised administrative operations. AI-assisted document intelligence is a separate capability under development; the conceptual flow below does not imply that the complete AI pipeline is operational.

## Architecture components

### 1. Digital legal-assistance platform

The platform provides:
- Client registration and legal-assistance requests.
- Case records, timelines and case-related updates.
- Private case-document handling.
- Advocate workspaces for assigned matters.
- Administrative case assignment and operational oversight.

Access to case information is intended to be limited according to user roles and case-level permissions.

### 2. Document handling

Authorised users select case documents for review. Document handling includes validation and preservation of the original source material. Scanned documents may require OCR to make their text machine-readable.

### 3. Privacy-preserving preparation — in development

The planned privacy layer includes detection of identifying information, pseudonymisation and minimisation of information before any appropriately authorised AI processing.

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

The architecture is intended to support:
- Role-based and case-appropriate access.
- Confidential handling of case documents.
- Data minimisation and controlled processing.
- Traceability to source material.
- Appropriate records of access and processing.
- Retention and deletion practices aligned with approved requirements.

These are design requirements; their implementation and effectiveness must be assessed in the relevant operational context.

## Conceptual architecture flow

The diagram separates the existing digital platform from AI capabilities under development and the required advocate review.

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

    KIOSK["Separate custodial kiosk feasibility pathway — subject to institutional approval"]
    KIOSK -.-> ACCESS
```

## Human oversight and privacy

Advocates remain responsible for verifying source material, assessing AI-supported information and deciding what action to take. AI-generated or extracted material must not be treated as an authoritative case record without appropriate review.

Sensitive case information requires confidentiality, controlled access and appropriate data-handling safeguards. Pseudonymisation is a risk-reduction measure, not a guarantee that information cannot be re-identified.

## Custodial access

YOLARA is assessing the feasibility of a controlled kiosk model focused on **Nairobi Industrial Area Prison**. The proposed pathway considers restricted sessions, secure session teardown, document scanning, device hardening, confidentiality, accessibility, network availability, maintenance, institutional procedures and data-protection requirements.

The kiosk is shown as a separate access pathway because its feasibility and any testing or deployment depend on institutional engagement, approvals and agreed procedures. It is not represented as an operational prison service.

## Scope

This document describes the public, conceptual architecture of HAKI. It is not a complete production deployment diagram and omits sensitive production topology, credentials and security configurations. The digital platform capabilities and AI development activities are described separately so that proposed or developing components are not mistaken for deployed production functionality.
