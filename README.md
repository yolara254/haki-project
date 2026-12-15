# HAKI by YOLARA

**Connecting people to justice. Equipping advocates with intelligence.**

HAKI is an integrated digital justice platform built by **Young Offenders Legal Aid and Reform Advocacy (YOLARA)** in Kenya. It connects people seeking legal assistance with advocates and brings together digital access, custodial access work and advocate-facing legal intelligence.

For many people, getting legal assistance is not as simple as finding a lawyer. A journey to an office can mean transport costs a family cannot afford. For someone who depends on casual work, taking a day away can mean losing the wages needed to feed their family — or risking the next day's work. People living outside Nairobi face an additional barrier.

**Access to justice should not depend on how deep your pockets are.** HAKI uses technology to reduce avoidable barriers between people and legal assistance while strengthening the work of advocates.

## The platform today

HAKI is live at **[haki.yolara.org](https://haki.yolara.org)**.

The operational platform supports:
- User registration and secure sign-in.
- Legal-assistance requests and case intake.
- Case information and private document handling.
- Case events and hearing-related information.
- Advocate workspaces for assigned matters.
- Administrative workflows for case allocation and oversight.

## One platform, three connected capabilities

### 1. Digital access to legal assistance

HAKI gives people a digital route to request legal assistance, submit information and documents, and remain connected to case-related workflows. Coming to seek legal assistance should not itself become a source of financial vulnerability.

Digital access complements in-person consultations, prison visits and court attendance where the matter requires them.

### 2. Access for people in custody

YOLARA has started exploring how HAKI kiosks extend the same digital legal-assistance service into prisons and correctional facilities. Feasibility testing has started at **Nairobi Industrial Area Remand Prison**.

The work examines a controlled facility-based access point, including a restricted device, secure browser, document scanning, session isolation and secure session teardown. This work remains at feasibility and institutional-engagement stage; it is not represented as an operational prison service or approved prison-wide deployment.

### 3. Legal intelligence for advocates

Grassroots legal-aid organisations often work with small teams and limited resources. HAKI's Evidence Intelligence Engine is being developed to extend the capacity of authorised advocates through document intelligence, evidence organisation, chronology and contradiction analysis, Kenyan legal research and adversarial review.

Advocates retain responsibility for legal advice, interpretation, strategy and decisions. AI does not decide a person's guilt, innocence, liberty or legal rights.

## The two-stage intelligence workflow

HAKI separates preliminary understanding of a potential matter from full case intelligence after representation is accepted.

### Stage 1 — Preliminary Case Assessment

When documents are uploaded through an authorised intake workflow, HAKI securely stores the originals and begins trusted extraction, OCR and privacy preparation. Direct identifiers and contextual re-identification risks are assessed. Preliminary AI assessment uses task-scoped pseudonymised content; unprotected sensitive documents are not sent to external AI providers.

The **Case Intake and Assessment Agent** prepares an evidence-linked brief covering the nature of the matter, parties, allegations, procedural history, important dates, urgent issues, missing information and questions requiring clarification. Each factual statement links to the uploaded document and page or passage.

HAKI reconstructs identities through a protected server-side service before the brief reaches the authorised advocate. The advocate sees real names and identities, not pseudonyms, and decides whether to accept representation, request more information, decline or refer the matter.

### Stage 2 — Full Case Processing

After accepting representation, the advocate starts full analysis through a dedicated **Full Case Processing** control in the advocate workspace.

HAKI prepares case-scoped pseudonymisation and presents a privacy review. The advocate checks and approves or corrects the proposed pseudonymisation before external analytical processing begins.

The five specialised agents then analyse approved pseudonymised material:
1. Document Intelligence Agent.
2. Evidence Analyst Agent.
3. Chronology and Contradiction Agent.
4. Kenyan Legal Research Agent.
5. Adversarial Review Agent.

The Intelligence Orchestrator coordinates their work. Deterministic Verification and Quality Control check source references, quotations, dates, citations, completeness and processing status. Once checks finish, HAKI automatically reconstructs identities before presenting findings in the advocate workspace and Evidence Ledger.

**Advocates work with real names and identities. Pseudonyms remain an internal privacy control for AI processing.**

## Privacy and professional responsibility

Original documents remain unchanged and authoritative. Identity mappings stay in a separately protected vault. Analytical agents and external model providers do not access the mapping vault. Pseudonymisation reduces exposure but does not equal anonymisation; residual contextual identification risk is assessed before external processing.

Advocates remain responsible for legal judgement and decisions. AI does not make decisions about a person's guilt, innocence, liberty or legal rights.

## Project status

| Area | Current position |
| --- | --- |
| Digital legal-assistance platform | Live |
| Case and advocate workflows | Operational |
| Custodial kiosk | Feasibility testing and institutional engagement |
| Two-stage AI intelligence architecture | Defined; implementation and validation in development |
| Six specialised agent roles | Specified; implementation and validation in development |
| Privacy-preserving processing and identity reconstruction | Architecture defined; implementation and validation in development |

For implementation maturity, see [Platform Status](docs/PLATFORM-STATUS.md) and the [Technical Roadmap](docs/TECHNICAL-ROADMAP.md).

## About YOLARA

HAKI is developed by **[Young Offenders Legal Aid and Reform Advocacy (YOLARA)](https://www.yolara.org)**, a Kenyan non-profit organisation working to prevent the criminalisation of disadvantaged children and young people through access to justice, safe spaces and economic opportunities.

## Explore HAKI

- **Live platform:** [haki.yolara.org](https://haki.yolara.org)
- **YOLARA:** [yolara.org](https://www.yolara.org)
- **Project documentation:** [docs](docs/)
- **Reference architecture:** [HAKI reference architecture](docs/HAKI-REFERENCE-ARCHITECTURE.md)
- **Privacy and responsible AI:** [Privacy-preserving AI](docs/PRIVACY-PRESERVING-AI.md) · [Responsible AI principles](docs/RESPONSIBLE-AI-PRINCIPLES.md)
- **Custodial access:** [Custodial kiosk feasibility](docs/CUSTODIAL-KIOSK-FEASIBILITY.md)

---

*Access to justice should not depend on how deep your pockets are.*
