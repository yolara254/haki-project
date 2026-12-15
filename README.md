# HAKI by YOLARA

**Connecting people to justice. Equipping advocates with intelligence.**

HAKI is an integrated digital justice and legal intelligence platform being developed by **Young Offenders Legal Aid and Reform Advocacy (YOLARA)** in Kenya. It is designed to connect people who need legal assistance with advocates, while developing privacy-preserving, evidence-grounded AI infrastructure to help authorised legal professionals understand, organise, interrogate and verify complex case information.

**The central idea:** access to an advocate is essential, but effective representation also depends on the advocate having the tools and information infrastructure needed to work through complex cases. HAKI brings these two needs together in one connected platform.

- **Live platform:** https://haki.yolara.org
- **Developed by:** https://www.yolara.org
- **Public project repository:** https://github.com/yolara254/haki-project

---

## The problem HAKI is addressing

People navigating the criminal justice system can face practical barriers to finding legal assistance, explaining their circumstances, sharing documents and staying connected to legal representatives. Digital access alone does not resolve these barriers, but it can provide a more structured route into legal support and case management.

At the same time, advocates serving underserved communities may have to work through large, fragmented and document-intensive case files with limited access to specialised research and evidence-management tools. Important information can be difficult to locate, compare and verify across statements, records and other documents.

These are connected problems. Connecting someone to an advocate is one part of access to justice; equipping that advocate to work effectively with complex information is another.

HAKI is being developed to address both sides of this challenge.

## One platform, three connected layers

HAKI is conceived as one integrated platform rather than a client application and a separate AI product. The shared case-management environment connects the people seeking assistance with the advocates handling their matters.

### 1. Digital Justice Infrastructure

The digital justice layer supports the pathway between a person seeking legal assistance and an authorised advocate.

Its workflows include:
- Digital registration and legal-assistance requests.
- Case intake and structured case records.
- Secure case-document handling.
- Case events, hearing information and progress workflows.
- Advocate workspaces for assigned matters.
- Administrative case allocation and oversight.

### 2. Legal Intelligence Infrastructure

The legal intelligence layer is being developed for **authorised legal professionals only**. It is intended to operate within the advocate's permitted case workflow, using information the advocate is authorised to access. It is not a public chatbot or an autonomous legal-advice service for clients.

The proposed HAKI Evidence Intelligence Engine explores how AI-assisted analysis can remain connected to documentary evidence. Its development direction includes:

- **Document intelligence:** reading, classifying and extracting information from digital and scanned legal documents.
- **Evidence ledger:** linking factual claims and extracted information to identifiable source documents, pages or passages.
- **Chronology analysis:** organising events and dates into reviewable timelines.
- **Contradiction analysis:** highlighting potential inconsistencies across documents and statements for advocate investigation.
- **Kenyan legal research:** locating relevant legislation and judicial authorities with source references.
- **Verification:** independently checking selected details such as quotations, dates, calculations, citations and source references.
- **Adversarial review:** challenging preliminary analysis and surfacing alternative interpretations, gaps and weaknesses.

These are development objectives, not a claim that every capability is already implemented or validated. The public status document distinguishes current platform operations from work in development and proposed architecture.

### 3. Trust and Privacy Infrastructure

Privacy, confidentiality and accountability are not optional additions to the AI layer. They are design requirements across the platform.

The trust and privacy layer includes:
- Role- and case-appropriate access controls.
- Data minimisation and purpose-limited processing.
- Task-scoped pseudonymisation where appropriate.
- Protection of original documents and any identity mappings.
- Source traceability and reviewable processing records.
- Retention, deletion and incident-response governance.
- Human review and correction of AI-supported information.

Pseudonymisation reduces exposure of direct identifiers; it does not guarantee anonymity. Contextual details can still reveal identity, so sensitive case information requires layered safeguards.

## How the layers work together

A person submits a request for legal assistance and, where appropriate, shares case information through HAKI. The matter is managed within the platform and made available to the advocate assigned to it, subject to permissions. The advocate may use authorised intelligence tools to examine selected case material. Any AI-supported claim should remain traceable to its source and subject to professional review before it is relied upon.

The person seeking justice gets access to an advocate. The advocate gets better tools to pursue justice.

## The HAKI Evidence Intelligence Engine

The proposed Evidence Intelligence Engine is the technical centrepiece of HAKI's legal-intelligence development.

The question guiding this work is:

> How can AI help legal professionals analyse complex criminal case information without losing the connection between an analytical claim and the actual evidence that supports it?

HAKI's approach is to combine task-specific AI assistance with an evidence ledger, independent verification, controlled orchestration and advocate review. Rather than treating a fluent AI-generated summary as sufficient, the system is intended to preserve the path from a claim back to its source.

The emerging design uses specialised analytical capabilities supported by non-LLM orchestration, verification and quality-control services. The goal is not to add agents for their own sake, but to make complex analysis more traceable, reviewable and useful in professional workflows.

See the [Evidence Intelligence documentation](docs/evidence-intelligence/README.md) and the [Public-Interest Technology Thesis](docs/PUBLIC-INTEREST-TECHNOLOGY-THESIS.md).

## Human agency and responsible use

HAKI is designed to strengthen human legal capacity, not displace it.

- AI-supported information is assistive and must be reviewed by an authorised legal professional.
- Advocates remain responsible for legal interpretation, advice, strategy and decisions.
- The system must not autonomously determine guilt, innocence, bail, sentencing, detention or other matters affecting liberty or legal rights.
- Documents are treated as untrusted input; embedded instructions must not override system controls or authorised workflows.
- Unverified, incomplete or unsupported claims must be identified rather than presented as established facts.
- People must have appropriate routes to question or correct inaccurate information in their case records.

## Custodial access: feasibility work

YOLARA is assessing the feasibility of extending secure digital access to legal assistance into custodial environments, with a focus on Nairobi Industrial Area Prison. The work considers controlled kiosk access, document scanning, restricted sessions, confidentiality, device security, accessibility and institutional procedures.

This is a feasibility and institutional-engagement workstream. It is not a claim that HAKI is an operational prison service or that a prison-wide deployment has been approved. Any testing or implementation is subject to relevant institutional approvals and agreed procedures.

## Why this work matters beyond one platform

HAKI begins with the practical needs of people and advocates in Kenya's criminal justice context. The wider technical question has relevance to other resource-constrained justice systems: how can public-interest institutions use AI to strengthen professional capacity without surrendering confidentiality, evidence integrity or human accountability?

The long-term ambition is to document and, where safe and appropriate, release reusable methods, specifications and components that other legal-aid organisations, public-interest technologists and researchers can inspect, adapt and improve. This repository is a public project showcase; it is not the production application codebase, and not every proposed component is currently implemented or released as reusable software.

## Development status and evidence

HAKI combines an operational digital legal-assistance and case-management platform with AI capabilities under development and further architectural proposals. These stages must not be conflated.

- [Platform and development status](docs/PLATFORM-STATUS.md)
- [HAKI public profile](docs/HAKI-PUBLIC-PROFILE.md)
- [Reference architecture](docs/HAKI-REFERENCE-ARCHITECTURE.md)
- [Technical roadmap](docs/TECHNICAL-ROADMAP.md)
- [Privacy-preserving AI](docs/PRIVACY-PRESERVING-AI.md)
- [Responsible AI principles](docs/RESPONSIBLE-AI-PRINCIPLES.md)
- [Custodial kiosk feasibility](docs/CUSTODIAL-KIOSK-FEASIBILITY.md)

## Developed by YOLARA

**Young Offenders Legal Aid and Reform Advocacy (YOLARA)** is a Kenyan non-profit organisation working to prevent the criminalisation of disadvantaged children and young people through access to justice, safe spaces and economic opportunities.

HAKI is YOLARA's digital justice innovation: connecting access to legal assistance with the information infrastructure advocates need to serve people navigating the justice system.

---

*Technology should make justice more accessible while protecting the privacy, dignity and agency of the people it is meant to serve.*
