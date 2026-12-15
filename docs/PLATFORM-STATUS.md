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

## 3. Two-stage AI-assisted legal intelligence

**Development status: Architecture defined; implementation and validation in development**

HAKI's intelligence architecture separates preliminary understanding of a potential matter from full case intelligence after an advocate accepts representation.

### Stage 1 — Preliminary Case Assessment

An authorised intake upload starts secure document intake, extraction, OCR, identifier detection, contextual re-identification assessment, pseudonymisation and privacy validation.

The **Case Intake and Assessment Agent** prepares an evidence-linked preliminary brief covering the nature of the matter, parties, allegations, procedural history, important dates, urgent issues, missing information and questions requiring clarification.

The brief undergoes source checks and controlled server-side identity reconstruction before it reaches the authorised advocate. The advocate sees real names and identities and records the representation decision: accept, request more information, decline or refer.

Stage 1 is specified in the architecture. The complete automated pipeline and end-to-end validation remain in development.

### Stage 2 — Full Case Processing

After accepting representation, the advocate initiates full analysis through a dedicated **Full Case Processing** control in the advocate workspace.

HAKI prepares case-scoped pseudonymisation and contextual risk checks, then presents the privacy review to the advocate. External analytical processing begins only after the required approval.

Five specialised agents then process approved task-scoped pseudonymised content:
1. Document Intelligence Agent.
2. Evidence Analyst Agent.
3. Chronology and Contradiction Agent.
4. Kenyan Legal Research Agent.
5. Adversarial Review Agent.

The Intelligence Orchestrator coordinates agent dependencies. The Verification Engine checks deterministic source and citation properties. The Quality Control Engine checks completeness and unresolved failures. HAKI reconstructs identities through a separate protected server-side service after analysis, verification and quality control and before findings reach the advocate-facing Evidence Ledger and workspace.

Stage 2, the five-agent workflow, the privacy review gate and automatic identity reconstruction are specified in the architecture. Implementation and end-to-end validation remain in development.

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
| Stage 1 preliminary case assessment | Architecture defined; implementation in development | Upload-triggered privacy preparation, preliminary agent assessment, source checks and identity-resolved advocate brief are specified. |
| Stage 2 full case processing | Architecture defined; implementation in development | Advocate initiation, pseudonymisation review, five-agent analysis, verification, quality control and identity reconstruction are specified. |
| Six specialised agent roles | Specified; implementation and validation in development | One Case Intake and Assessment Agent and five full-analysis agents are defined. |
| Trust, privacy and security | Cross-cutting architecture and ongoing validation | Safeguards cover both intelligence stages and all platform access channels. |

