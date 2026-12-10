# HAKI reference architecture

**Status:** Public conceptual reference, not a production deployment diagram.

## Goals
- Provide secure digital legal-assistance workflows.
- Protect confidential case information through least privilege and data minimisation.
- Evaluate document intelligence without unnecessary identity exposure.
- Keep legal judgement with qualified human professionals.
- Make behaviour auditable and independently evaluable.

## Logical components
1. Digital legal-assistance platform: registration, requests, private documents, timelines, advocate communication and case workflows.
2. Document ingestion: future validation, provenance recording and OCR for permitted documents.
3. Privacy layer: future identifier detection and pseudonymisation before any authorised external model processing.
4. AI orchestration: future model-agnostic routing, constrained tasks, structured outputs and model/version records.
5. Human review: advocate verification and approval before legal use.
6. Governance: proportionate access, processing and review audit records.

Pseudonymisation reduces exposure but is not anonymisation. Contextual details and separately held mappings may still permit re-identification.

## Conceptual flow
```mermaid
flowchart TD
 A[Client or advocate] --> B[Authorised case access]
 B --> C[Document validation]
 C --> D[OCR - future]
 D --> E[Identifier detection - future]
 E --> F[Pseudonymisation - future]
 F --> G[Approved model orchestration - future]
 G --> H[Structured outputs]
 H --> I[Advocate verification]
 I --> J[Human-approved workflow]
```

## Status boundaries
AI document processing, OCR orchestration and LLM-assisted analysis are not enabled in production at the time of writing. The custodial kiosk is a feasibility concept and has not been deployed. This document omits sensitive production topology and configuration.
