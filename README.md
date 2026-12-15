# HAKI by YOLARA

**Connecting people to justice. Equipping advocates with intelligence.**

HAKI is an integrated digital justice and legal intelligence platform developed by **Young Offenders Legal Aid and Reform Advocacy (YOLARA)** in Kenya. It connects people who need legal assistance with advocates and provides privacy-preserving information infrastructure to help authorised legal professionals understand, organise, interrogate and verify complex case information.

**The central idea:** access to an advocate is essential, but effective representation also depends on the advocate having the tools and information infrastructure needed to work through complex cases. HAKI brings these two needs together in one connected platform.

- **Live platform:** https://haki.yolara.org
- **Developed by:** https://www.yolara.org
- **Public project repository:** https://github.com/yolara254/haki-project

---

## The problem HAKI is addressing

People navigating the criminal justice system can face practical barriers to finding legal assistance, explaining their circumstances, sharing documents and staying connected to legal representatives. Digital access alone does not resolve these barriers, but it can provide a more structured route into legal support and case management.

At the same time, advocates serving underserved communities may have to work through large, fragmented and document-intensive case files with limited access to specialised research and evidence-management tools. Important information can be difficult to locate, compare and verify across statements, records and other documents.

These are connected problems. Connecting someone to an advocate is one part of access to justice; equipping that advocate to work effectively with complex information is another.

HAKI addresses both sides of this challenge.

## One platform, three connected layers

HAKI is one integrated platform rather than a client application and a separate AI product. Its shared case-management environment connects the people seeking assistance with the advocates handling their matters.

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

The legal intelligence layer operates as an **advocate-only intelligence environment** within HAKI's authorised case workflows. It works with case information that the advocate is permitted to access. It is not a public chatbot or an autonomous legal-advice service for clients.

The HAKI Evidence Intelligence Engine brings together AI-assisted analysis and evidence verification to help legal professionals examine complex case material. Its capabilities include:

- **Document intelligence:** reading, classifying and extracting information from digital and scanned legal documents.
- **Evidence ledger:** linking factual claims and extracted information to identifiable source documents, pages or passages.
- **Chronology analysis:** organising events and dates into reviewable timelines.
- **Contradiction analysis:** highlighting potential inconsistencies across documents and statements for advocate investigation.
- **Kenyan legal research:** locating relevant legislation and judicial authorities with source references.
- **Verification:** independently checking selected details such as quotations, dates, calculations, citations and source references.
- **Adversarial review:** challenging preliminary analysis and surfacing alternative interpretations, gaps and weaknesses.

These capabilities are designed to make legal analysis more systematic, traceable and reviewable. Advocates remain responsible for checking source material, evaluating the analysis and deciding how it is used in legal work.

### 3. Trust and Privacy Infrastructure

Trust and privacy controls operate across the platform. They govern how sensitive information is accessed, separated, processed, reviewed and retained.

A central mechanism is **pseudonymisation**. Within authorised processing workflows, direct identifiers are separated from the case material used for analysis and replaced with pseudonymous references. For example, a person's name may be represented as `CLIENT_001` in the material being processed.

The identity mapping that connects a pseudonymous reference to the actual person is held separately and protected through restricted, authorised access. This allows case information to be processed with less unnecessary exposure of direct identifiers while preserving the ability of an authorised professional to reconnect the information to the correct person when required for legal work.

The trust and privacy layer includes:
- **Pseudonymisation and identity separation:** replacing direct identifiers in authorised processing workflows and keeping the re-identification mapping separate.
- **Role- and case-based access controls:** limiting access to information according to a person's role and authorisation for the specific matter.
- **Data minimisation and purpose limitation:** restricting processing to the information and purposes required for the authorised task.
- **Original document protection:** preserving source records and controlling access to original documents.
- **Evidence traceability:** maintaining links between analytical information and its supporting source material.
- **Processing accountability:** supporting review of how sensitive information is accessed and used.
- **Retention, deletion and incident-response governance:** establishing controls for information throughout its lifecycle.
- **Human review and correction:** keeping professional oversight over AI-supported information and enabling correction where necessary.

Together, these controls make privacy, confidentiality and accountability part of the platform's operating architecture.

## Human agency and responsible use

HAKI strengthens human legal capacity; it does not displace it.

- AI-supported information is assistive and is reviewed by an authorised legal professional.
- Advocates remain responsible for legal interpretation, advice, strategy and decisions.
- The system does not autonomously determine guilt, innocence, bail, sentencing, detention or other matters affecting liberty or legal rights.
- Documents are treated as untrusted input; embedded instructions do not override system controls or authorised workflows.
- Unverified, incomplete or unsupported claims are identified rather than presented as established facts.
- People have appropriate routes to question or correct inaccurate information in their case records.

## Custodial access: feasibility work

YOLARA is assessing the feasibility of extending secure digital access to legal assistance into custodial environments, with a focus on Nairobi Industrial Area Prison. The work considers controlled kiosk access, document scanning, restricted sessions, confidentiality, device security, accessibility and institutional procedures.

This is a feasibility and institutional-engagement workstream. HAKI is not represented as an operational prison service or as a prison-wide deployment that has been approved. Any testing or implementation is subject to relevant institutional approvals and agreed procedures.

## Why this work matters beyond one platform

HAKI begins with the practical needs of people and advocates in Kenya's criminal justice context. The wider technical question has relevance to other resource-constrained justice systems: how can public-interest institutions use AI to strengthen professional capacity without surrendering confidentiality, evidence integrity or human accountability?

The long-term ambition is to document and, where safe and appropriate, release reusable methods, specifications and components that other legal-aid organisations, public-interest technologists and researchers can inspect, adapt and improve. This repository is a public project showcase; it is not the production application codebase, and not every component described here has been implemented or released as reusable software.

## Development status and technical documentation

HAKI's digital legal-assistance and case-management workflows are operational. Its legal-intelligence capabilities continue to be developed and integrated, with attention to evidence traceability, verification and advocate oversight. The custodial kiosk remains at the feasibility and institutional-engagement stage.

The documents below provide further detail on the platform, its architecture, safeguards and development:

- [Platform and development status](docs/PLATFORM-STATUS.md)
- [HAKI public profile](docs/HAKI-PUBLIC-PROFILE.md)
- [Reference architecture](docs/HAKI-REFERENCE-ARCHITECTURE.md)
- [Technical roadmap](docs/TECHNICAL-ROADMAP.md)
- [Privacy-preserving AI](docs/PRIVACY-PRESERVING-AI.md)
- [Responsible AI principles](docs/RESPONSIBLE-AI-PRINCIPLES.md)
- [Custodial kiosk feasibility](docs/CUSTODIAL-KIOSK-FEASIBILITY.md)
- [Evidence Intelligence documentation](docs/evidence-intelligence/README.md)
- [Public-interest technology thesis](docs/PUBLIC-INTEREST-TECHNOLOGY-THESIS.md)

## Developed by YOLARA

**Young Offenders Legal Aid and Reform Advocacy (YOLARA)** is a Kenyan non-profit organisation working to prevent the criminalisation of disadvantaged children and young people through access to justice, safe spaces and economic opportunities.

HAKI is YOLARA's digital justice innovation: connecting access to legal assistance with the information infrastructure advocates need to serve people navigating the justice system.

---

*Technology should make justice more accessible while protecting the privacy, dignity and agency of the people it is meant to serve.*
