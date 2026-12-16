# HAKI by YOLARA

**Connecting people to justice. Equipping advocates with intelligence.**

HAKI is an integrated digital justice platform developed by **Young Offenders Legal Aid and Reform Advocacy (YOLARA)** in Kenya. It begins with a simple conviction: access to justice is not determined by how much money a person has, where they live or how much time away from work their circumstances allow.

For a low-income family, travelling to a legal-aid office often forces a choice between paying for transport and meeting another household need. For someone who earns a living through casual work, taking a day to visit an office means losing that day's income — and sometimes risking the next day's work as well. For people living outside Nairobi, the distance adds another barrier to seeking help. Seeking legal assistance must never become another source of financial vulnerability.

These realities shape HAKI. We use technology to make legal assistance easier to reach, to explore secure access for people in custody, and to give advocates better tools to serve clients well — even when a grassroots organisation has limited staff, time and research resources.

HAKI brings three connected capabilities into one platform:

- **Access to justice:** a digital route for people to request legal assistance, share relevant information and remain connected to the legal-assistance process without every interaction requiring a physical office visit.
- **Custodial access:** YOLARA has started exploring how HAKI kiosks extend the same digital legal-assistance service into prisons and correctional facilities. Feasibility testing has started at Nairobi Industrial Area Remand Prison.
- **Advocate intelligence:** privacy-conscious, evidence-grounded AI capabilities that help authorised advocates understand potential matters and prepare accepted cases with stronger document, evidence and research support.

These are not three separate products. They are connected parts of one justice infrastructure: making it easier to seek help, extending that possibility to people in custody, and strengthening the advocates working on their behalf.

- **Live platform:** https://haki.yolara.org
- **Developed by:** https://www.yolara.org
- **Public project repository:** https://github.com/yolara254/haki-project

---

## The human problem behind HAKI

Access to justice is often discussed in terms of laws, courts and legal rights. But for many families, the first barrier comes much earlier: getting to the person able to help.

A client often lacks the transport fare to reach an office. Some live several hours from Nairobi, where our offices are based. Some depend on casual wages that their families need for daily essentials. Taking time off to visit an office means losing income needed for food, rent or school costs. In insecure work, absence also carries the risk of being replaced. Seeking legal help must not force a family to take on another financial risk.

The same practical pressures affect the organisations trying to provide that help. Physical prison visits take advocates' time and money, especially when travel is frequent or distances are long. Grassroots organisations work with limited budgets and small teams. They cannot always afford extensive travel or dedicated research capacity, even when a case deserves careful attention. That does not mean their clients deserve less thoughtful support.

HAKI is our response to these realities. It is not technology for its own sake. It is an effort to remove avoidable barriers between people and legal assistance, while helping a small team use its time and resources more effectively.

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

Digital access does not remove every need for a physical meeting, court attendance or in-person support. It reduces avoidable journeys and makes it easier for people to take the first step without immediately sacrificing a day's wages or paying transport they do not have.

The platform does not guarantee representation, a particular legal outcome or the resolution of a case.

### 2. Custodial access through secure kiosks

For people in custody, the barriers are different but just as real. Personal phones and unrestricted internet access are often unavailable. Physical visits by advocates involve travel, scheduling and costs that are difficult for both clients and resource-constrained legal-aid organisations to sustain.

YOLARA has started exploring how HAKI kiosks extend the same digital legal-assistance service into prisons and correctional facilities. Feasibility testing has started at **Nairobi Industrial Area Remand Prison**.

The technical design examines:
- A managed Windows 11 Pro kiosk environment with restricted access.
- A touchscreen interface and locked-down browser.
- Controlled document scanning, with the Epson WorkForce DS-530 II identified as the scanner target.
- A local .NET 8 Scanner Bridge service.
- Session isolation, inactivity handling, sign-out and secure session teardown.
- Confidentiality, accessibility, connectivity, maintenance and institutional procedures.

The kiosk connects a person in custody to HAKI's existing legal-assistance and case-management workflows. It complements confidential consultations, physical prison visits and court processes where the matter requires them.

This work remains at feasibility and institutional-engagement stage. It is not an operational prison service, completed pilot or approved prison-wide deployment. Testing and implementation within a custodial facility follow the required institutional approvals and agreed procedures.

### 3. Legal intelligence for advocates

Grassroots legal-aid organisations often have to do more with less. A small team handles multiple matters without a dedicated researcher, extensive administrative support or the time to manually search every lengthy document and legal authority. Yet clients deserve careful preparation, thorough research and considered representation.

HAKI is developing a privacy-preserving Evidence Intelligence Engine for **authorised advocates and legal professionals**. Its purpose is to help advocates use their time more effectively and strengthen case preparation — not to replace advocates or outsource legal judgement to a machine.

## GPT-powered Legal Intelligence Engine

HAKI is developing one GPT-powered Legal Intelligence Engine for authorised advocates. The same underlying GPT model performs five specialised analytical functions through separate, coordinated processing tasks. This preserves specialist analysis without requiring five independent AI agents.

### Advocate-led review and privacy approval

A person seeking assistance submits a request and relevant documents through HAKI. HAKI securely stores the original documents unchanged. An advocate first reviews the request and original material, assesses the matter and authorises detailed AI-assisted processing.

Once authorised, HAKI uses document-processing services—not an AI agent—to extract text from digital documents and OCR scanned pages. This makes the contents searchable and machine-readable while preserving document and page references. Extraction and OCR do not themselves perform legal analysis.

A dedicated server-side privacy pipeline identifies direct identifiers and contextual details that could expose identity, then replaces identifying information with consistent, case-scoped pseudonymous references. The identity mapping is stored separately in a protected server-side vault.

HAKI validates the pseudonymised material and presents it to the advocate. The advocate checks proposed replacements and contextual risks, corrects issues and explicitly approves the material before external AI processing. If validation or approval is incomplete, external AI processing does not proceed.

The GPT engine receives only approved pseudonymised text and controlled document/page references needed to ground its analysis. It does not receive original identifiable files or access to the identity-mapping vault. Original records remain authoritative and available to the advocate through HAKI's controlled access and source-reference workflow.

### Five specialised analytical functions

1. **Document Intelligence** — classifies documents, identifies purpose and structure, organises extracted information and locates important passages.
2. **Evidence Analysis** — examines factual propositions, evidential relevance, supporting and contradicting material, evidentiary gaps and matters requiring investigation.
3. **Chronology and Contradiction Analysis** — constructs source-linked timelines and identifies inconsistent accounts, dates, sequences and unresolved differences.
4. **Kenyan Legal Research** — researches relevant Kenyan legislation, case law and legal principles using appropriate legal sources, with references for advocate inspection.
5. **Adversarial Review** — tests arguments, identifies unsupported assertions, examines alternative interpretations and surfaces evidential or legal weaknesses.

The **AI Intelligence Orchestrator** coordinates tasks, manages structured outputs and carries relevant case context between analytical stages. Independent Verification checks source references, quotations, dates and legal citation metadata where deterministic checks are possible. Quality Control identifies incomplete tasks, missing source links and unresolved failures. These are separate control processes, not additional AI agents.

After analysis and verification, a separate permission-controlled server-side service reconstructs identities before the authorised advocate reviews results in the Evidence Ledger and workspace. The advocate receives identity-resolved findings and source references, not pseudonym-only reports.

**One GPT Engine. Five Specialised Functions. One Advocate-Led Workflow.**

The advocate establishes the legal context, authorises processing, approves the pseudonymised material and evaluates the results. GPT supports professional preparation; it does not replace legal judgment or decide guilt, innocence, bail, sentencing, detention or other matters affecting liberty or legal rights.

### Development status

The five analytical functions and end-to-end workflow remain in development and require controlled synthetic testing and validation. A configured model or implemented provider adapter does not by itself establish validated legal-intelligence performance.

## How the three capabilities work together

A person seeks assistance through HAKI's digital platform or, subject to institutional arrangements, through a controlled custodial kiosk. Their request and permitted case information enter the shared case-management workflow. Stage 1 prepares a source-linked preliminary brief so an advocate understands the matter and make a representation decision. After accepting representation, the advocate initiates Stage 2 through **Full Case Processing** and reviews the privacy preparation before detailed analysis starts.

The point is not to eliminate every physical interaction or to automate legal work. It is to reserve in-person visits for when they are genuinely needed, reduce avoidable travel for clients and advocates, and make more time and resources available for the work that matters.

## Trust, privacy and human agency

The people using HAKI share sensitive and deeply personal information. Convenience never comes at the cost of confidentiality, dignity or control.

Privacy, confidentiality and accountability apply across all three capabilities:
- Role- and case-appropriate access controls.
- Data minimisation and purpose-limited processing.
- Secure handling of original case documents and identity mappings.
- Task-scoped pseudonymisation and privacy validation before external AI processing.
- Advocate approval of Stage 2 pseudonymisation before full analysis.
- Automatic identity reconstruction before advocate presentation.
- Session isolation and secure teardown on shared kiosk devices.
- Source traceability and reviewable processing records.
- Retention, deletion and incident-response governance.
- Human review and correction of AI-supported information.

Pseudonymisation reduces exposure of direct identifiers; it does not guarantee anonymity. Contextual details also create re-identification risk and are assessed as part of privacy preparation.

Advocates remain responsible for legal interpretation, advice, strategy and decisions. AI does not decide guilt, innocence, bail, sentencing, detention or other matters affecting liberty or legal rights.

## Development status and evidence

HAKI combines an operational digital legal-assistance and case-management platform with custodial kiosk feasibility work and AI capabilities in development. These stages are distinct.

- [Platform and development status](docs/PLATFORM-STATUS.md)
- [HAKI public profile](docs/HAKI-PUBLIC-PROFILE.md)
- [Reference architecture](docs/HAKI-REFERENCE-ARCHITECTURE.md)
- [Advocate-led document processing](docs/architecture/AUTOMATIC-DOCUMENT-INGESTION.md)
- [Intelligence orchestration](docs/architecture/INTELLIGENCE-ORCHESTRATION.md)
- [GPT engine and five analytical functions](docs/agents/AGENT-SPECIFICATIONS.md)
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

HAKI begins with a practical belief: access to justice is not determined by a person's ability to pay for transport, take unpaid time away from work, travel to Nairobi or access a well-resourced organisation.

Its wider ambition is to connect digital access, secure custodial access and responsible legal intelligence so grassroots legal-aid organisations extend their reach while protecting the people who rely on them.

This repository is a public project showcase, not the production application codebase. It contains no confidential client records, private case documents or production credentials. The status of each capability remains documented separately.

## Developed by YOLARA

**Young Offenders Legal Aid and Reform Advocacy (YOLARA)** is a Kenyan non-profit organisation working to prevent the criminalisation of disadvantaged children and young people through access to justice, safe spaces and economic opportunities.

HAKI is YOLARA's digital justice innovation: making legal assistance more reachable, exploring secure access for people in custody, and equipping advocates to make the most of limited time and resources.

---

*Access to justice is not determined by how deep your pockets are.*
