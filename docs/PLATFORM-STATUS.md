# HAKI platform and development status

**Status reviewed:** 15 December 2026

HAKI is an integrated digital justice initiative with three connected capabilities: digital access to legal assistance, secure custodial access through kiosks, and legal intelligence for advocates. Their current maturity differs and is set out separately below.

## 1. Digital legal assistance and case management

**Platform status: Operational**

The platform supports client registration and authentication, legal-assistance requests, private document uploads, case timelines, client–advocate communication, advocate case workflows and administrative assignment.

YOLARA has reported 200+ legal assistance requests and 40+ cases opened and assigned since October 2026. These are early usage figures, not resolved-case or outcome figures.

The operational platform is the shared foundation for online access, case management and the future integration of custodial kiosk and advocate-intelligence workflows.

## 2. Custodial access and kiosk infrastructure

**Status: Feasibility and institutional engagement**

YOLARA is developing and assessing a controlled HAKI kiosk model focused on **Nairobi Industrial Area Prison**. The kiosk is intended to provide a restricted physical access point into the same HAKI legal-assistance platform, particularly for people in custody who may not have personal devices or unrestricted internet access.

The technical design and feasibility work cover:
- Windows 11 Pro locked-down kiosk configuration.
- Touchscreen access and restricted browser use.
- Controlled document scanning, with the Epson WorkForce DS-530 II identified as the scanner target.
- A local .NET 8 Windows Scanner Bridge design.
- Session isolation, inactivity handling, sign-out and secure session teardown.
- Device restrictions, confidentiality, accessibility, connectivity, maintenance and institutional procedures.

These are design and feasibility components. This status does not claim that a kiosk is installed and operating inside the prison, that a completed custodial pilot has taken place, or that a prison-wide deployment has been approved. Any testing or implementation is subject to relevant institutional approvals and agreed procedures.

The kiosk work is a core access-to-justice workstream because it explores how people in custodial environments can reach the same legal-assistance service through an appropriate controlled access channel.

## 3. AI-assisted legal intelligence for advocates

**Development status: In development**

HAKI is being developed to assist authorised legal professionals with document-intensive legal workflows. The development areas include:
- Legal-document reading and review support.
- Automatic, upload-triggered document ingestion and asynchronous analysis orchestration, as an architectural direction requiring implementation and end-to-end validation.
- Optical Character Recognition (OCR) for scanned documents.
- Identifier detection and pseudonymisation.
- Structured information extraction.
- Evidence-linked case information organisation and analysis.
- Chronology and potential contradiction analysis.
- Kenyan legal research and source checking.
- Human review and verification of AI-supported outputs.

The proposed Evidence Intelligence Engine includes specialised analytical roles supported by orchestration, deterministic verification and quality controls. This is a development direction, not a claim that every component is deployed, independently evaluated or production-ready.

## 4. Trust, privacy and human oversight

Privacy, confidentiality and accountability apply across online access, custodial kiosks and advocate intelligence.

Requirements include appropriate role- and case-based access, secure document handling, kiosk session isolation, data minimisation, retention and deletion controls, source traceability and proportionate auditability.

Advocates remain responsible for legal judgement and decisions. AI-supported information must be reviewed against source material before it is relied upon in legal work. AI must not autonomously determine guilt, innocence, bail, sentencing, detention or other matters affecting liberty or legal rights.

## 5. Summary of maturity

| Capability | Current status | What this means |
|---|---|---|
| Digital legal assistance and case management | Operational | The online platform supports legal-assistance and case-management workflows. |
| Custodial kiosk access | Feasibility and institutional engagement | Technical design and institutional feasibility are being assessed; no operational prison deployment is claimed. |
| Advocate legal intelligence | In development | AI-assisted document and case-analysis capabilities are being developed and require validation. |
| Trust, privacy and security | Cross-cutting requirements and ongoing work | Safeguards must be validated across all platform channels and workflows. |
