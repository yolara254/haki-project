# HAKI platform and development status

**Status reviewed:** 15 December 2026

HAKI is an integrated digital justice platform with three connected capabilities: digital access to legal assistance, custodial access through kiosks, and legal intelligence for advocates. The operational maturity of each capability is reported separately.

## 1. Digital legal assistance and case management

**Platform status: Operational**

The platform supports client registration and authentication, legal-assistance requests, private document uploads, case timelines, client–advocate communication, advocate case workflows and administrative assignment.

YOLARA has reported 200+ legal-assistance requests and 40+ cases opened and assigned since October 2026. These are early usage figures, not resolved-case or outcome figures.

The operational platform is the shared foundation for online access, case management and future integration of custodial kiosk and advocate-intelligence workflows.

## 2. Custodial access and kiosk infrastructure

**Status: Feasibility testing and institutional engagement**

YOLARA has started exploring how HAKI kiosks extend the same digital legal-assistance service into prisons and correctional facilities. Feasibility testing has started at **Nairobi Industrial Area Remand Prison**.

The technical design and feasibility work cover:
- Windows 11 Pro locked-down kiosk configuration.
- Touchscreen access and restricted browser use.
- Controlled document scanning, with the Epson WorkForce DS-530 II identified as the scanner target.
- A local .NET 8 Windows Scanner Bridge design.
- Session isolation, inactivity handling, sign-out and secure session teardown.
- Device restrictions, confidentiality, accessibility, connectivity, maintenance and institutional procedures.

The work remains at feasibility and institutional-engagement stage. This status does not represent an installed operational prison kiosk, a completed custodial pilot or an approved prison-wide deployment. Testing and implementation within a custodial facility follow relevant institutional approvals and agreed procedures.

The kiosk work is a core access-to-justice workstream. It extends the same HAKI legal-assistance service into a controlled custodial access environment.

## 3. GPT-powered legal intelligence

**Development status: Engine and workflow defined; implementation and end-to-end validation in development**

HAKI is developing one GPT-powered Legal Intelligence Engine for advocates. The same underlying GPT model performs five specialised analytical functions through separate, coordinated tasks: Document Intelligence, Evidence Analysis, Chronology and Contradiction Analysis, Kenyan Legal Research, and Adversarial Review.

The workflow is advocate-led. An advocate reviews the request and original documents, assesses the matter and authorises detailed processing. HAKI extracts digital text and performs OCR on scanned pages, then applies server-side identifier detection, contextual risk assessment, pseudonymisation and privacy validation. The advocate reviews, corrects and approves the proposed pseudonymised material before external AI processing. A failed check or missing approval blocks external processing.

The AI Intelligence Orchestrator coordinates the five functions. Independent Verification checks source references, quotations, dates and legal citation metadata where deterministic checks are possible. Quality Control checks completeness and unresolved failures. A separate permission-controlled server-side service reconstructs identities after analysis and checks and before advocate presentation.

The GPT engine receives approved pseudonymised text and controlled source references—not original identifiable files or the identity-mapping vault. Original documents remain unchanged and authoritative.

The five analytical functions, orchestration, privacy approval workflow and end-to-end identity reconstruction are defined in the architecture. Implementation and end-to-end validation remain in development. A configured model or provider adapter does not establish validated legal-intelligence performance.

## 4. Trust, privacy and human oversight

Privacy, confidentiality and accountability apply across online access, custodial kiosks and advocate intelligence.

The architecture defines role- and case-based access, secure document handling, data minimisation, identifier detection, contextual re-identification assessment, task-scoped pseudonymisation, a separately protected identity-mapping vault, controlled identity reconstruction, source traceability, retention and deletion controls, prompt-injection protection and proportionate auditability.

Original documents remain unchanged and authoritative. Analytical agents and external model providers do not access the identity-mapping vault. Pseudonymisation reduces exposure but does not equal anonymisation; residual contextual re-identification risk remains part of privacy validation.

Advocates retain responsibility for legal judgement and decisions. AI does not autonomously determine guilt, innocence, bail, sentencing, detention or other matters affecting liberty or legal rights.

## 5. Summary of maturity

| Capability | Current status | What this means |
|---|---|---|
| Digital legal assistance and case management | Operational | The online platform supports legal-assistance and case-management workflows. |
| Custodial kiosk access | Feasibility testing and institutional engagement | Kiosk feasibility work has started at Nairobi Industrial Area Remand Prison; no operational prison deployment is claimed. |
| Five specialised analytical functions | Specified; implementation and validation in development | One GPT-powered engine performs five coordinated analytical tasks; these are not five independent AI agents. |
| Trust, privacy and security | Cross-cutting architecture and ongoing validation | Safeguards cover both intelligence stages and all platform access channels. |
