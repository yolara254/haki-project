# HAKI by YOLARA

**Connecting people to justice. Equipping advocates with intelligence.**

HAKI is an integrated digital justice platform being developed by **Young Offenders Legal Aid and Reform Advocacy (YOLARA)** in Kenya. It begins with a simple conviction: access to justice should not depend on how much money a person has, where they live or how much time away from work they can afford.

For a low-income family, travelling to a legal-aid office can mean choosing between paying for transport and meeting another household need. For someone who earns a living through casual work, taking a day to visit an office may mean losing that day's income — and sometimes risking the next day's work as well. For people living outside Nairobi, the distance can make seeking help even harder. A visit to ask for legal assistance should never become another source of financial vulnerability.

These realities shape HAKI. We use technology to make legal assistance easier to reach, to explore secure access for people in custody, and to give advocates better tools to serve clients well — even when a grassroots organisation has limited staff, time and research resources.

HAKI brings three connected capabilities into one platform:

- **Access to justice:** a digital route for people to request legal assistance, share relevant information and remain connected to the legal-assistance process without every interaction requiring a physical office visit.
- **Custodial access:** a controlled kiosk model being developed and assessed to extend access to HAKI within prison environments, including for people who may not have personal devices or unrestricted internet access.
- **Advocate intelligence:** privacy-conscious, evidence-grounded AI capabilities in development to help authorised advocates organise, analyse, research and verify complex case information.

These are not three separate products. They are connected parts of one justice infrastructure: making it easier to seek help, extending that possibility to people in custody, and strengthening the advocates working on their behalf.

- **Live platform:** https://haki.yolara.org
- **Developed by:** https://www.yolara.org
- **Public project repository:** https://github.com/yolara254/haki-project

---

## The human problem behind HAKI

Access to justice is often discussed in terms of laws, courts and legal rights. But for many families, the first barrier comes much earlier: getting to the person who can help.

A client may need transport fare they do not have. They may live several hours from Nairobi, where our offices are based. They may be a casual labourer whose family depends on the wages earned that day. Taking time off to visit an office can mean losing income needed for food, rent or school costs. In insecure work, being absent can also mean being replaced. The decision to seek legal help should not force a family to take on another financial risk.

The same practical pressures affect the organisations trying to provide that help. Physical prison visits take advocates' time and money, especially when travel is frequent or distances are long. Grassroots organisations work with limited budgets and small teams. They cannot always afford extensive travel or dedicated research capacity, even when a case deserves careful attention. That does not mean their clients should receive less thoughtful support.

HAKI is our response to these realities. It is not technology for its own sake. It is an effort to remove avoidable barriers between people and legal assistance, while helping a small team use its time and resources more effectively.

## One platform, three connected capabilities

### 1. Digital access to legal assistance

The digital justice layer provides a structured pathway between a person seeking help and an authorised advocate. It is intended to reduce the need for routine physical visits where a matter can be initiated, information shared or progress managed remotely.

Current platform workflows include:
- User registration and authentication.
- Legal-assistance requests and case intake.
- Structured case records and case-related information.
- Private case-document handling.
- Case events, hearing information and progress workflows.
- Advocate workspaces for assigned matters.
- Administrative case allocation and operational oversight.

Digital access cannot remove every need for a physical meeting, court attendance or in-person support. It can, however, reduce avoidable journeys and make it easier for people to take the first step without immediately sacrificing a day's wages or paying transport they may not have.

The platform does not, by itself, guarantee representation, a particular legal outcome or the resolution of a case.

### 2. Custodial access through secure kiosks

For people in custody, the barriers are different but just as real. Personal phones and unrestricted internet access may not be available. Physical visits by advocates can involve travel, scheduling and costs that are difficult for both clients and resource-constrained legal-aid organisations to sustain.

HAKI's custodial kiosk work explores a controlled access point through which people in prison could reach the same legal-assistance platform. The model is being assessed with a focus on Nairobi Industrial Area Prison.

Its technical design considers:
- A managed Windows 11 Pro kiosk environment with restricted access.
- A touchscreen interface and locked-down browser.
- Controlled document scanning, with the Epson WorkForce DS-530 II identified as the scanner target.
- A local Scanner Bridge service to support controlled scanner communication.
- Session isolation, inactivity handling, sign-out and secure session teardown.
- Confidentiality, accessibility, connectivity, maintenance and institutional procedures.

The kiosk is intended to connect a person in custody to HAKI's existing legal-assistance and case-management workflows. It is not a substitute for necessary confidential consultations, physical visits or court processes. It is a way to explore whether some steps — such as requesting assistance or submitting documents — can be made more accessible and less dependent on repeated travel.

The hardware and security architecture are design targets for feasibility and controlled implementation. YOLARA's work remains at the feasibility and institutional-engagement stage. This is not a completed prison pilot, operational prison service or approved prison-wide deployment. Any testing or implementation is subject to relevant institutional approvals and agreed procedures.

### 3. Legal intelligence for advocates

Technology can also help address the resource constraints faced by grassroots legal-aid organisations. A small team may not have a dedicated legal researcher, a large support staff or the capacity to spend hours manually searching through lengthy files and authorities. Yet clients still deserve careful preparation, thorough research and considered representation.

That is why HAKI is developing an AI-supported legal-intelligence layer for **authorised legal professionals only**. The aim is not to replace advocates or outsource legal judgement to a machine. It is to help advocates make better use of limited time and resources by organising complex material and supporting research and verification.

The proposed HAKI Evidence Intelligence Engine is designed around **automatic, event-driven document ingestion**. When a person seeking assistance submits a document through an authorised HAKI workflow, the upload should trigger secure intake and processing. The client should not need an advocate to re-upload the document or manually start routine analysis. Documents that cannot yet be safely associated with a case should enter an authorised pending-association workflow rather than being analysed against an unrelated matter.

The intended processing sequence is:

1. Securely store and register the original document, retaining its case, request and uploader context.
2. Validate the file and extract text, using OCR for scanned material where an approved service is configured.
3. Detect direct identifiers and prepare task-scoped pseudonymised content within HAKI's trusted processing boundary.
4. Keep the identity-to-token mapping in a separately protected vault; do not expose it to analytical agents or external model providers.
5. Automatically queue the relevant analytical tasks and update the case's Evidence Ledger as new material is processed.
6. Run independent verification and quality checks, then present draft findings to the authorised advocate for review.

The proposed Evidence Intelligence Engine explores:
- **Document intelligence:** reading, classifying and extracting information from digital and scanned legal documents.
- **Evidence ledger:** linking candidate factual claims to identifiable source documents, pages or passages.
- **Chronology analysis:** organising events and dates into reviewable timelines.
- **Contradiction analysis:** highlighting potential inconsistencies for advocate investigation.
- **Kenyan legal research:** locating relevant legislation and judicial authorities with source references.
- **Verification:** checking selected details such as quotations, dates, calculations, citations and source references.
- **Adversarial review:** surfacing alternative interpretations, evidentiary gaps and weaknesses.

The ambition is to help a small legal-aid team work with greater reach and consistency, so that limited organisational resources do not automatically translate into limited preparation for the people it serves. These are development objectives, not a claim that every capability is already implemented or validated.

## How the three capabilities work together

A person may seek assistance through HAKI's digital platform or, subject to institutional arrangements, through a controlled custodial kiosk. Their request and permitted case information enter the shared case-management workflow. An authorised advocate reviews the matter and may use legal-intelligence capabilities as they become available and are validated.

The point is not to eliminate every physical interaction or to automate legal work. It is to reserve in-person visits for when they are genuinely needed, reduce avoidable travel for clients and advocates, and make more of the time and resources available for the work that matters.

## Trust, privacy and human agency

The people using HAKI may be sharing sensitive and deeply personal information. Convenience must never come at the cost of confidentiality, dignity or control.

Privacy, confidentiality and accountability apply across all three capabilities:
- Role- and case-appropriate access controls.
- Data minimisation and purpose-limited processing.
- Secure handling of original case documents and identity mappings.
- Task-scoped pseudonymisation where appropriate.
- Session isolation and secure teardown on shared kiosk devices.
- Source traceability and reviewable processing records.
- Retention, deletion and incident-response governance.
- Human review and correction of AI-supported information.

Pseudonymisation reduces exposure of direct identifiers; it does not guarantee anonymity. Contextual details can still reveal identity and require layered safeguards.

Advocates remain responsible for legal interpretation, advice, strategy and decisions. AI must not autonomously determine guilt, innocence, bail, sentencing, detention or other matters affecting liberty or legal rights.

## Development status and evidence

HAKI combines an operational digital legal-assistance and case-management platform with custodial kiosk feasibility work and AI capabilities under development. These stages must not be conflated.

- [Platform and development status](docs/PLATFORM-STATUS.md)
- [HAKI public profile](docs/HAKI-PUBLIC-PROFILE.md)
- [Reference architecture](docs/HAKI-REFERENCE-ARCHITECTURE.md)
- [Automatic document ingestion](docs/architecture/AUTOMATIC-DOCUMENT-INGESTION.md)
- [Intelligence orchestration](docs/architecture/INTELLIGENCE-ORCHESTRATION.md)
- [Five agent specifications](docs/agents/AGENT-SPECIFICATIONS.md)
- [Evidence Ledger design](docs/evidence-ledger/EVIDENCE-LEDGER.md)
- [Pseudonymisation architecture](docs/privacy/PSEUDONYMISATION-ARCHITECTURE.md)
- [Token mapping vault](docs/privacy/TOKEN-MAPPING-VAULT.md)
- [Secure identity reconstruction](docs/privacy/SECURE-RECONSTRUCTION.md)
- [Evidence intelligence flow diagram](diagrams/HAKI-EVIDENCE-INTELLIGENCE-FLOW.md)
- [Technical roadmap](docs/TECHNICAL-ROADMAP.md)
- [Privacy-preserving AI](docs/PRIVACY-PRESERVING-AI.md)
- [Responsible AI principles](docs/RESPONSIBLE-AI-PRINCIPLES.md)
- [Custodial kiosk feasibility](docs/CUSTODIAL-KIOSK-FEASIBILITY.md)

## Public-interest ambition

HAKI begins with a practical belief: access to justice should not be determined by a person's ability to pay for transport, take unpaid time away from work, travel to a city or wait for a well-resourced organisation to assist them.

Its wider ambition is to explore how digital access, secure custodial access and responsible legal intelligence can help grassroots legal-aid organisations extend their reach while protecting the people who rely on them.

This repository is a public project showcase, not the production application codebase. It does not contain confidential client records, private case documents or production credentials. Not every proposed component is currently implemented or released as reusable software.

## Developed by YOLARA

**Young Offenders Legal Aid and Reform Advocacy (YOLARA)** is a Kenyan non-profit organisation working to prevent the criminalisation of disadvantaged children and young people through access to justice, safe spaces and economic opportunities.

HAKI is YOLARA's digital justice innovation: helping people reach legal assistance without unnecessary barriers, exploring secure access for people in custody, and equipping advocates to make the most of limited time and resources.

---

*Access to justice should not depend on how deep your pockets are.*
