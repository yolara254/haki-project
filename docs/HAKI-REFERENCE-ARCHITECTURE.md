# HAKI reference architecture

**Status:** Public conceptual reference for the development of HAKI.

## Goals
- Provide secure digital legal-assistance workflows.
- Protect confidential case information through least privilege and data minimisation.
- Develop document intelligence for legal workflows using privacy-conscious processing.
- Support legal-document reading, OCR, information extraction, pseudonymisation and case analysis.
- Keep legal judgement with qualified human professionals.
- Make behaviour auditable and reviewable.
- Assess secure custodial access through kiosk feasibility work at Nairobi Industrial Area Prison.

## Logical components
1. Digital legal-assistance platform: registration, requests, private documents, timelines, advocate communication and case workflows.
2. Document ingestion: document validation, provenance recording and OCR.
3. Privacy layer: identifier detection and pseudonymisation before appropriately authorised model processing.
4. AI assistance: task-specific document reading, structured extraction, information organisation and case analysis.
5. Human review: advocate verification and approval before legal use.
6. Governance: proportionate access, processing and review audit records.
7. Custodial access: controlled kiosk workflows subject to feasibility findings, institutional requirements and approvals.

Pseudonymisation reduces exposure but is not anonymisation. Contextual details and separately held mappings may still permit re-identification.

## Conceptual flow
```mermaid
flowchart TD
 A[Client or advocate] --> B[Authorised case access]
 B --> C[Document validation]
 C --> D[OCR and text extraction]
 D --> E[Identifier detection]
 E --> F[Pseudonymisation]
 F --> G[Authorised AI assistance]
 G --> H[Structured information and analysis]
 H --> I[Advocate verification]
 I --> J[Human-reviewed legal workflow]
 K[Privacy, access and audit safeguards] -.-> C
 K -.-> F
 K -.-> G
 K -.-> I
 L[Custodial kiosk feasibility] --> B
```

## Human oversight and privacy

AI-supported outputs are intended to assist legal professionals, not replace legal judgement. Advocates remain responsible for verifying source material, assessing outputs and deciding what action to take. Processing should be limited to authorised purposes and supported by appropriate privacy, confidentiality, access and retention safeguards.

## Custodial access

YOLARA's kiosk feasibility work at Nairobi Industrial Area Prison considers a controlled access model for people in custody. Areas of assessment include restricted sessions, secure teardown, document scanning, device hardening, confidentiality, accessibility, network availability, maintenance, institutional procedures and data-protection requirements. Any wider deployment remains subject to feasibility findings and relevant approvals.

## Scope

This is a public reference architecture, not a complete production deployment diagram. It omits sensitive production topology, credentials and security configurations. The components describe the architecture and capabilities being developed; they should not be read as a claim that every component is deployed in production.
