# HAKI by YOLARA
## Integrated digital justice and legal intelligence infrastructure

**Connecting people to justice. Equipping advocates with intelligence.**

### Overview

HAKI is an integrated digital justice and legal intelligence platform being developed by **Young Offenders Legal Aid and Reform Advocacy (YOLARA)** in Kenya. It is designed to connect people who need legal assistance with advocates, while developing privacy-preserving, evidence-grounded AI infrastructure to support authorised legal professionals working with complex criminal case information.

HAKI addresses two connected challenges in access to justice:

1. **Access to legal assistance:** people navigating the criminal justice system can face difficulties finding legal support, communicating their circumstances, sharing documents and following their matters.
2. **The information burden on advocates:** advocates serving underserved communities may need to review fragmented, document-heavy files without access to specialised tools for organising, comparing, researching and verifying case information.

HAKI brings the client-facing legal-assistance journey and the advocate's professional workflow together within one platform. Its AI development is intended to strengthen the advocate's ability to work with case information; it is not intended to provide autonomous legal advice to clients or replace professional judgement.

**Platform:** https://haki.yolara.org  
**Organisation:** https://www.yolara.org  
**Public project repository:** https://github.com/yolara254/haki-project

---

## The integrated platform

HAKI is organised around three connected layers, supported by a shared case-management platform.

### 1. Digital Justice Infrastructure

The digital justice layer provides a structured route for people to seek legal assistance and for authorised professionals to manage the resulting work.

Current platform workflows include:
- User registration and authentication.
- Legal-assistance requests and case intake.
- Structured case records and case-related information.
- Private case-document handling.
- Case events, hearing information and progress workflows.
- Advocate workspaces for assigned matters.
- Administrative case allocation and operational oversight.

The platform is intended to reduce practical friction in seeking and managing legal assistance. It does not, by itself, guarantee representation, a particular legal outcome or the resolution of a case.

### 2. Legal Intelligence Infrastructure

The legal intelligence layer is being developed for **authorised advocates and legal professionals**. It is intended to operate inside the advocate's authorised HAKI workspace, rather than requiring confidential case files to be transferred into a separate general-purpose AI service.

The proposed HAKI Evidence Intelligence Engine explores how AI can help advocates work through complex case material while preserving traceability to source evidence.

Its principal development capabilities are:

1. **Document Intelligence** — reading, classifying and extracting structured information from digital and scanned legal documents.
2. **Evidence Intelligence** — linking factual claims to source documents, pages or passages through a reviewable evidence ledger.
3. **Chronology and Contradiction Analysis** — organising events and identifying potential inconsistencies for human investigation.
4. **Kenyan Legal Research** — locating relevant legislation and judicial authorities with verifiable source references.
5. **Adversarial Review** — challenging preliminary analysis, identifying evidentiary gaps and surfacing alternative interpretations.

These capabilities are supported in the proposed architecture by an intelligence orchestrator, deterministic verification services and quality controls. This is a development direction; it should not be read as a statement that all components are already deployed, independently evaluated or production-ready.

### 3. Trust and Privacy Infrastructure

The trust and privacy layer supports both digital justice workflows and legal intelligence processing.

Its design requirements include:
- Role-based and case-level authorisation.
- Purpose limitation and data minimisation.
- Task-scoped pseudonymisation where appropriate.
- Separation and protection of identity mappings.
- Confidential handling of original case documents.
- Source-level traceability and reviewable processing records.
- Retention, deletion and incident-response controls.
- Human review, correction and accountability.

Pseudonymisation is a risk-reduction measure, not anonymisation. Contextual details may still permit re-identification and must be assessed.

---

## The technical question

The central technical question behind HAKI's legal-intelligence work is:

**How can AI help legal professionals analyse complex criminal case information without losing the connection between an analytical claim and the actual evidence that supports it?**

General-purpose AI can produce fluent summaries, but fluency alone does not establish that a statement is accurate, complete or supported by the record. In criminal legal work, an unsupported date, misattributed statement, inaccurate quotation or missed contradiction can matter.

HAKI is therefore exploring an evidence-grounded approach in which:
- Extracted facts and analytical claims are linked to identifiable source material.
- Original documents remain available for authorised professional review.
- Selected facts and references are checked using independent verification methods.
- Potential contradictions and gaps are presented as issues for investigation, not findings of fact.
- AI-generated material is clearly distinguished from verified source information.
- Advocates can correct, reject or disregard system outputs.

The aim is not to automate legal judgement. It is to make case information easier to inspect, organise and challenge while preserving professional accountability.

## Human agency and safeguards

HAKI's approach is guided by the following commitments:

- **Professional accountability:** advocates remain responsible for legal interpretation, advice, strategy and decisions.
- **No autonomous determinations:** AI must not decide guilt, innocence, bail, sentencing, detention or other matters affecting liberty or legal rights.
- **Evidence traceability:** analytical claims should be linked to sources and clearly marked when they cannot be verified.
- **Privacy by design:** processing should be limited to authorised purposes and the minimum information required.
- **Security by design:** access, storage, processing and audit mechanisms must be designed to protect confidential case information.
- **Transparency and correction:** AI-supported material should be identifiable, reviewable and correctable.
- **Adversarial scrutiny:** systems should be designed to expose weaknesses and alternative explanations, not merely reinforce an initial narrative.

## Custodial access and kiosk feasibility

YOLARA is assessing a controlled kiosk model to explore how people in custody could access digital legal assistance. The current feasibility work is focused on Nairobi Industrial Area Prison and considers device lockdown, secure document scanning, restricted sessions, confidentiality, accessibility, connectivity, maintenance and institutional procedures.

This work remains at the feasibility and institutional-engagement stage. It is not an operational prison service or an approved prison-wide deployment. Any testing or implementation is subject to relevant institutional approvals and agreed procedures.

## Public-interest technology ambition

HAKI begins with the needs of people navigating Kenya's criminal justice system and the advocates serving them. Its wider ambition is to explore an adaptable approach to trustworthy AI infrastructure for legal work in resource-constrained settings.

The project intends to document its architecture, safeguards, evaluation methods and lessons in a form that can be inspected by other public-interest technologists, legal-aid organisations and researchers. Where safe, useful and appropriately licensed, reusable specifications and technical components may be released for others to adapt.

This repository is a public project showcase, not the production application codebase. It does not contain confidential client records, private case documents or production credentials. The status of each capability is documented separately so that implemented, developing and proposed work remains distinguishable.

## Developed by YOLARA

**Young Offenders Legal Aid and Reform Advocacy (YOLARA)** is a Kenyan non-profit organisation working to prevent the criminalisation of disadvantaged children and young people through access to justice, safe spaces and economic opportunities.

HAKI is YOLARA's digital justice innovation, combining access to legal assistance with the development of advocate-centred, privacy-preserving legal intelligence infrastructure.

---

*The person seeking justice gets access to an advocate. The advocate gets better tools to pursue justice.*
