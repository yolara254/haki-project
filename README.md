# HAKI by YOLARA

**Connecting people to justice. Equipping advocates with intelligence.**

HAKI is an integrated digital justice platform being developed by **Young Offenders Legal Aid and Reform Advocacy (YOLARA)** in Kenya. It responds to a fundamental access-to-justice problem: people navigating the criminal justice system can struggle to reach legal assistance, particularly when they are in custody, while the advocates serving them often face fragmented, document-heavy case files and limited tools for examining them.

HAKI brings three connected capabilities into one platform:

- **Access to justice:** a digital route for people to request legal assistance, share relevant information and remain connected to the legal-assistance process.
- **Custodial access:** a controlled kiosk model being developed and assessed to extend access to HAKI within prison environments, including people who may not have personal devices or unrestricted internet access.
- **Advocate intelligence:** privacy-conscious, evidence-grounded AI capabilities in development to help authorised advocates organise, analyse, research and verify complex case information.

These are not three separate products. They are connected parts of one justice infrastructure: people need a way to reach legal assistance; custodial kiosks can make that route more accessible in prison settings; and advocates need effective tools to act on the information they receive.

- **Live platform:** https://haki.yolara.org
- **Developed by:** https://www.yolara.org
- **Public project repository:** https://github.com/yolara254/haki-project

---

## The access-to-justice problem

For people navigating the criminal justice system, access to legal assistance can be obstructed by practical barriers: not knowing how to reach an advocate, difficulty explaining a case, limited ability to share documents, lack of reliable communication and, for people in custody, restrictions on personal devices and internet access.

These barriers can make it harder for people to seek help, communicate relevant information and stay connected to the legal process. A digital platform can provide a more structured route to assistance, but that route must also be usable in environments where ordinary internet access is unavailable or inappropriate.

There is a second, connected challenge. Advocates serving underserved communities may have to review fragmented statements, records and other documents without specialised tools to organise, compare, research and verify the information. Better access to an advocate matters; so does giving that advocate the infrastructure to work effectively.

**HAKI addresses the whole pathway: reaching legal assistance, accessing it in custodial settings, and strengthening the advocate's ability to work with case information.**

## One platform, three connected capabilities

### 1. Digital access to legal assistance

The digital justice layer provides a structured pathway between a person seeking help and an authorised advocate.

Current platform workflows include:
- User registration and authentication.
- Legal-assistance requests and case intake.
- Structured case records and case-related information.
- Private case-document handling.
- Case events, hearing information and progress workflows.
- Advocate workspaces for assigned matters.
- Administrative case allocation and operational oversight.

The platform is intended to reduce practical friction in seeking and managing legal assistance. It does not, by itself, guarantee representation, a particular legal outcome or the resolution of a case.

### 2. Custodial access through secure kiosks

A person in custody may not have a personal smartphone, unrestricted internet access or a practical way to submit legal documents. HAKI's custodial kiosk work explores a controlled access point through which people in prison could reach the same legal-assistance platform.

The model is being assessed with a focus on Nairobi Industrial Area Prison. Its technical design considers:
- A managed Windows 11 Pro kiosk environment with restricted access.
- A touchscreen interface and locked-down browser.
- Controlled document scanning, with the Epson WorkForce DS-530 II identified as the scanner target.
- A local Scanner Bridge service to support controlled scanner communication.
- Session isolation, inactivity handling, sign-out and secure session teardown.
- Confidentiality, accessibility, connectivity, maintenance and institutional procedures.

The kiosk is intended to connect a person in custody to HAKI's existing legal-assistance and case-management workflows. It is not a separate legal service or an AI decision-making terminal. The hardware and security architecture are design targets for feasibility and controlled implementation, not a claim that a prison deployment is already operational.

YOLARA's work remains at the feasibility and institutional-engagement stage. It is not a completed prison pilot or an approved prison-wide deployment. Any testing or implementation is subject to relevant institutional approvals and agreed procedures.

### 3. Legal intelligence for advocates

The legal-intelligence layer is being developed for **authorised legal professionals only**. It is intended to operate within an advocate's permitted HAKI workflow, using information the advocate is authorised to access. It is not a public chatbot or an autonomous legal-advice service for clients.

The proposed HAKI Evidence Intelligence Engine explores:
- **Document intelligence:** reading, classifying and extracting information from digital and scanned legal documents.
- **Evidence ledger:** linking candidate factual claims to identifiable source documents, pages or passages.
- **Chronology analysis:** organising events and dates into reviewable timelines.
- **Contradiction analysis:** highlighting potential inconsistencies for advocate investigation.
- **Kenyan legal research:** locating relevant legislation and judicial authorities with source references.
- **Verification:** checking selected details such as quotations, dates, calculations, citations and source references.
- **Adversarial review:** surfacing alternative interpretations, evidentiary gaps and weaknesses.

These are development objectives, not a claim that every capability is already implemented or validated.

## How the three capabilities work together

A person may seek assistance through HAKI's digital platform or, subject to institutional arrangements, through a controlled custodial kiosk. Their request and permitted case information enter the shared case-management workflow. An authorised advocate reviews the matter and may use legal-intelligence capabilities as they become available and are validated. Any AI-supported claim should remain traceable to source material and subject to professional review.

The kiosk is therefore not an isolated hardware project. It is a physical access channel into the same digital justice infrastructure. The AI layer is not the purpose of the platform by itself; it is intended to strengthen the quality and capacity of the legal assistance that people are seeking.

## Trust, privacy and human agency

Privacy, confidentiality and accountability apply across all three capabilities.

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
- [Technical roadmap](docs/TECHNICAL-ROADMAP.md)
- [Privacy-preserving AI](docs/PRIVACY-PRESERVING-AI.md)
- [Responsible AI principles](docs/RESPONSIBLE-AI-PRINCIPLES.md)
- [Custodial kiosk feasibility](docs/CUSTODIAL-KIOSK-FEASIBILITY.md)

## Public-interest ambition

HAKI begins with the needs of people navigating Kenya's criminal justice system. Its wider ambition is to explore how digital access, secure custodial access and responsible legal intelligence can work together in resource-constrained justice systems.

This repository is a public project showcase, not the production application codebase. It does not contain confidential client records, private case documents or production credentials. Not every proposed component is currently implemented or released as reusable software.

## Developed by YOLARA

**Young Offenders Legal Aid and Reform Advocacy (YOLARA)** is a Kenyan non-profit organisation working to prevent the criminalisation of disadvantaged children and young people through access to justice, safe spaces and economic opportunities.

HAKI is YOLARA's digital justice innovation: helping people reach legal assistance, exploring secure access for people in custody, and equipping advocates with better information infrastructure.

---

*Technology should make justice more accessible while protecting the privacy, dignity and agency of the people it is meant to serve.*
