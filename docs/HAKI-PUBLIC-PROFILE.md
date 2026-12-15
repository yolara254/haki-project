# HAKI by YOLARA
## Digital access to justice. Better tools for advocates.

**Connecting people to justice. Equipping advocates with intelligence.**

HAKI is an integrated digital justice platform built by **Young Offenders Legal Aid and Reform Advocacy (YOLARA)** in Kenya. It connects people seeking legal assistance with advocates and brings digital access, custodial access work and advocate-facing legal intelligence into one governed platform.

For a person living on a low income, travelling to a legal-aid office can mean spending money needed for another household expense. For someone who depends on casual work, taking a day away can mean losing the wages needed to feed their family — or risking the next day's work. People living outside Nairobi face the added cost and difficulty of distance.

Coming to seek legal assistance should not itself become a source of vulnerability. **Access to justice should not depend on how deep a person's pockets are.**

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

The work examines a controlled facility-based access point, restricted device use, secure browser access, document scanning, session isolation and secure session teardown. The work remains at feasibility and institutional-engagement stage. It is not described as an operational prison service or approved prison-wide deployment.

### 3. Better tools for advocates

Grassroots legal-aid organisations often work with small teams and limited resources. Advocates handle lengthy documents, evidence organisation and legal research alongside client-facing work.

HAKI's Evidence Intelligence Engine is being developed to extend the capacity of authorised advocates through document intelligence, evidence organisation, chronology and contradiction analysis, Kenyan legal research and adversarial review. It strengthens professional preparation; it does not replace advocates or their judgement.

## The two-stage intelligence architecture

HAKI separates preliminary understanding of a potential matter from full case intelligence after representation is accepted.

### Stage 1 — Preliminary Case Assessment

An authorised document upload starts secure intake, extraction, OCR and privacy preparation. HAKI stores the original document unchanged, detects direct identifiers and contextual re-identification risks, and prepares task-scoped pseudonymised content.

The **Case Intake and Assessment Agent** prepares an evidence-linked case brief: what the matter concerns, parties, allegations, procedural history, important dates, urgent issues, missing information and questions requiring clarification. Each factual statement links to its source document and page or passage.

Preliminary AI assessment uses approved pseudonymised content. Unprotected sensitive documents are not sent to external AI providers. A protected server-side service reconstructs identities before the brief reaches the authorised advocate. The advocate sees real names and identities and decides whether to accept representation, request further information, decline or refer the matter.

### Stage 2 — Full Case Processing

After accepting representation, the advocate initiates full analysis through a dedicated **Full Case Processing** control in the advocate workspace.

HAKI prepares case-scoped pseudonymisation and presents a privacy review. The advocate checks and approves or corrects the proposed pseudonymisation before external analytical processing begins.

Five specialised agents then work on approved pseudonymised material:
1. Document Intelligence Agent.
2. Evidence Analyst Agent.
3. Chronology and Contradiction Agent.
4. Kenyan Legal Research Agent.
5. Adversarial Review Agent.

The Intelligence Orchestrator coordinates their work. Deterministic Verification and Quality Control examine source references, quotations, dates, legal citations and processing completeness. After verification and quality control, HAKI automatically reconstructs identities before findings appear in the advocate-facing Evidence Ledger and workspace.

**Pseudonyms protect identities during AI processing. They are never the working identity format presented to the advocate.**

## Privacy and professional responsibility

Original documents remain unchanged and authoritative. Identity mappings are stored separately in a protected vault. Analytical agents and external model providers do not access that vault. Pseudonymisation reduces exposure but does not equal anonymisation; contextual re-identification risk remains part of the privacy assessment.

Advocates remain responsible for legal advice, interpretation, strategy and decisions. AI does not decide guilt, innocence, liberty or legal rights. Findings remain traceable to uploaded source material and authoritative legal sources.

## Project status

| Area | Current position |
| --- | --- |
| Digital legal-assistance platform | Live |
| Case and advocate workflows | Operational |
| Custodial kiosk | Feasibility testing and institutional engagement |
| Two-stage AI intelligence architecture | Defined; implementation and validation in development |
| Six specialised agent roles | Specified; implementation and validation in development |
| Privacy-preserving processing and identity reconstruction | Architecture defined; implementation and validation in development |

See [Platform Status](PLATFORM-STATUS.md), [Technical Roadmap](TECHNICAL-ROADMAP.md) and [HAKI Reference Architecture](HAKI-REFERENCE-ARCHITECTURE.md).

## About YOLARA

**Young Offenders Legal Aid and Reform Advocacy (YOLARA)** is a Kenyan non-profit organisation working to prevent the criminalisation of disadvantaged children and young people through access to justice, safe spaces and economic opportunities.

HAKI is YOLARA's digital justice platform: helping people reach legal assistance, exploring secure access for people in custody and equipping advocates with better tools to pursue justice.

---

*Access to justice should not depend on how deep your pockets are.*
