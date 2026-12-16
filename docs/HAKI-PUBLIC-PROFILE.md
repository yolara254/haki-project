# HAKI by YOLARA
## Digital access to justice. Better tools for advocates.

**Connecting people to justice. Equipping advocates with intelligence.**

HAKI is an integrated digital justice platform developed by **Young Offenders Legal Aid and Reform Advocacy (YOLARA)** in Kenya. It connects people seeking legal assistance with advocates, while bringing digital access, custodial access work and legal intelligence into one connected platform.

For a person living on a low income, travelling to a legal-aid office often means spending money needed for another household expense. For someone who depends on casual work, taking a day away means losing the wages needed to feed their family — or risking the next day's work. People living outside Nairobi face the added cost and difficulty of distance.

Coming to seek legal assistance is not itself another source of vulnerability. **Access to justice is not determined by how deep a person's pockets are.**

HAKI uses technology to reduce avoidable barriers for people seeking help and to support the advocates working with them. It brings together digital access to legal assistance, custodial kiosk feasibility work and an Evidence Intelligence Engine for authorised advocates.

**Platform:** https://haki.yolara.org  
**Organisation:** https://www.yolara.org  
**Project repository:** https://github.com/yolara254/haki-project

---

## The platform today

HAKI is a live digital platform supporting:
- User registration and authentication.
- Legal-assistance requests and case intake.
- Structured case records and case-related information.
- Private case-document uploads and handling.
- Case events, hearing information and progress workflows.
- Advocate workspaces for assigned matters.
- Administrative case allocation and operational oversight.

## Three connected areas of work

### 1. Digital access to legal assistance

HAKI gives people a digital route to request legal assistance, share information and documents, and remain connected to case-related workflows. It reduces avoidable barriers without treating digital contact as a replacement for in-person consultations, prison visits or court attendance where the matter requires them.

### 2. Access for people in custody

YOLARA has started exploring how HAKI kiosks extend the same digital legal-assistance service into prisons and correctional facilities. Feasibility testing has started at **Nairobi Industrial Area Remand Prison**.

The work examines a controlled facility-based access point, restricted device use, secure browser access, document scanning, session isolation and secure session teardown. The work remains at feasibility and institutional-engagement stage. It is not described as an operational prison service, completed pilot or approved prison-wide deployment.

The kiosk connects a person in custody to the same HAKI legal-assistance platform. It complements confidential consultations, physical prison visits and court processes where the matter requires them.

### 3. Better tools for advocates

Grassroots legal-aid organisations often work with small teams and limited resources. Advocates handle lengthy documents, evidence organisation and legal research alongside client-facing work. Clients deserve careful preparation, thorough research and considered representation.

HAKI's Evidence Intelligence Engine is being developed to extend the capacity of authorised advocates through document intelligence, evidence organisation, chronology and contradiction analysis, Kenyan legal research and adversarial review. It strengthens professional preparation; it does not replace advocates or their judgement.

## GPT-powered Legal Intelligence Engine

HAKI is developing one GPT-powered Legal Intelligence Engine for authorised advocates. The same underlying GPT model performs five specialised analytical functions through separate, coordinated processing tasks rather than five independent AI agents.

### Advocate-led review and privacy approval

When a person submits a legal-assistance request and uploads documents, HAKI securely stores the original documents unchanged. An advocate first reviews the request and original material, assesses the matter and authorises detailed AI-assisted processing.

Once authorised, HAKI extracts text from digital documents and uses OCR to read scanned pages. These document-processing services make content searchable and machine-readable while preserving document and page references; they do not themselves perform legal analysis.

A dedicated server-side privacy pipeline identifies direct identifiers and contextual details that could reveal identity, then replaces identifying information with consistent, case-scoped pseudonymous references. The identity mapping is stored separately in a protected server-side vault.

HAKI validates the pseudonymised material and presents it to the advocate. The advocate checks proposed replacements and contextual risks, corrects issues and explicitly approves the material before external AI processing. If validation or approval is incomplete, external AI processing does not proceed.

The GPT engine receives only approved pseudonymised text and controlled source references. It does not receive original identifiable files or access to the identity-mapping vault. Original documents remain unchanged and authoritative.

### Five specialised analytical functions

1. **Document Intelligence** — classifies documents, identifies purpose and structure, organises extracted information and locates important passages.
2. **Evidence Analysis** — examines factual propositions, evidential relevance, supporting and contradicting material, and gaps requiring investigation.
3. **Chronology and Contradiction Analysis** — builds source-linked timelines and identifies inconsistent accounts, dates, sequences and unresolved differences.
4. **Kenyan Legal Research** — researches relevant Kenyan legislation, case law and legal principles using appropriate sources and traceable references.
5. **Adversarial Review** — tests arguments, identifies unsupported assertions and considers alternative interpretations and legal or evidential weaknesses.

The **AI Intelligence Orchestrator** sequences tasks and manages structured outputs and relevant case context. Independent Verification checks source references, quotations, dates and citation metadata where deterministic checks are possible. Quality Control identifies incomplete tasks and unresolved failures.

After analysis and checks, a separate permission-controlled server-side service reconstructs identities before the authorised advocate receives findings in the Evidence Ledger and workspace.

**One GPT Engine. Five Specialised Functions. One Advocate-Led Workflow.**

The five functions and end-to-end privacy workflow remain in development and require controlled synthetic testing and validation. The operational status of the digital platform, kiosk feasibility work and AI development is reported separately in [Platform Status](PLATFORM-STATUS.md).

## Privacy and professional responsibility

Original documents remain unchanged and authoritative. Identity mappings are stored separately in a protected vault. Analytical agents and external model providers do not access that vault. Pseudonymisation reduces exposure but does not equal anonymisation; contextual re-identification risk remains part of the privacy assessment.

Advocates remain responsible for legal advice, interpretation, strategy and decisions. AI does not decide guilt, innocence, liberty or legal rights. Findings remain traceable to uploaded source material and authoritative legal sources.

## Project status

| Area | Current position |
| --- | --- |
| Digital legal-assistance platform | Live |
| Case and advocate workflows | Operational |
| Custodial kiosk | Feasibility testing and institutional engagement |
| GPT-powered Legal Intelligence Engine | Architecture defined; implementation and validation in development |
| Five specialised analytical functions | Specified; implementation and validation in development |
| Privacy-preserving processing and identity reconstruction | Architecture defined; implementation and validation in development |

See [Platform Status](PLATFORM-STATUS.md), [Technical Roadmap](TECHNICAL-ROADMAP.md) and [HAKI Reference Architecture](HAKI-REFERENCE-ARCHITECTURE.md).

## About YOLARA

**Young Offenders Legal Aid and Reform Advocacy (YOLARA)** is a Kenyan non-profit organisation working to prevent the criminalisation of disadvantaged children and young people through access to justice, safe spaces and economic opportunities.

HAKI is YOLARA's digital justice platform: helping people reach legal assistance, exploring secure access for people in custody and equipping advocates with better tools to pursue justice.

---

*Access to justice is not determined by how deep your pockets are.*
