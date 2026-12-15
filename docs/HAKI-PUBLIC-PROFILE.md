# HAKI by YOLARA
## Integrated digital justice infrastructure

**Connecting people to justice. Equipping advocates with intelligence.**

### Overview

HAKI is an integrated digital justice platform being developed by **Young Offenders Legal Aid and Reform Advocacy (YOLARA)** in Kenya. Its starting point is an access-to-justice problem: people navigating the criminal justice system can face significant barriers to finding legal assistance, communicating their circumstances, sharing documents and staying connected to the legal process. These barriers can be especially pronounced for people in custody, who may not have personal devices or unrestricted internet access.

HAKI brings together three mutually reinforcing capabilities:

1. **Digital access to legal assistance** — a structured platform through which people can request legal assistance, submit relevant information and engage with the legal-assistance process.
2. **Secure custodial access** — a controlled kiosk model being assessed to make the same HAKI service accessible to people in prison.
3. **Advocate legal intelligence** — privacy-conscious, evidence-grounded AI capabilities in development to help authorised advocates work through complex case information.

The three capabilities form one connected justice infrastructure. Digital access creates a route to assistance; custodial kiosks explore how that route can reach people whose access to ordinary digital services is restricted; and legal intelligence is intended to strengthen the advocate's ability to review and act on the information received.

**Platform:** https://haki.yolara.org  
**Organisation:** https://www.yolara.org  
**Public project repository:** https://github.com/yolara254/haki-project

---

## The problem HAKI addresses

Access to justice is not simply a question of whether legal rights exist. People must also be able to reach legal assistance, explain what has happened, share relevant information and maintain a connection with the people handling their matters.

In practice, these steps can be difficult. People may not know where to seek help, may have limited means to communicate or share documents, or may struggle to follow the progress of a matter. In custodial settings, restrictions on personal devices, internet access and movement create additional barriers to seeking assistance and communicating with an advocate.

The advocate's side of the problem is also important. Legal professionals serving underserved communities may work with large, fragmented and document-heavy case files. Finding relevant information, comparing accounts, reconstructing events and checking legal authorities can be time-consuming and difficult without appropriate information tools.

HAKI responds to both sides of the same justice problem: **people need a practical route to legal assistance, and advocates need the tools and information infrastructure to provide effective representation.**

## 1. Digital access to legal assistance

HAKI's digital justice platform provides a structured route for people to seek legal assistance and for authorised professionals to manage the resulting work.

Current platform workflows include:
- User registration and authentication.
- Legal-assistance requests and case intake.
- Structured case records and case-related information.
- Private case-document handling.
- Case events, hearing information and progress workflows.
- Advocate workspaces for assigned matters.
- Administrative case allocation and operational oversight.

The platform is intended to reduce practical friction in seeking and managing legal assistance. It does not, by itself, guarantee representation, a particular legal outcome or the resolution of a case.

## 2. Secure custodial access through kiosks

People in custody can face particular barriers to legal assistance. A person may not have a personal smartphone, unrestricted internet access or a practical way to submit supporting documents. A controlled kiosk could provide a structured access point without opening unrestricted access to the internet or unrelated device functions.

YOLARA is assessing a HAKI kiosk model focused on **Nairobi Industrial Area Prison**. The proposed kiosk connects to the same HAKI digital legal-assistance platform; it is not a separate legal service.

The technical feasibility work considers:
- A managed Windows 11 Pro environment configured for restricted kiosk use.
- A touchscreen interface and locked-down browser limited to the intended HAKI workflow.
- Secure document scanning, with the Epson WorkForce DS-530 II identified as the scanner target.
- A local Scanner Bridge service to support controlled scanner communication.
- Session isolation, inactivity handling, sign-out and secure session teardown.
- Confidentiality, accessibility, connectivity, maintenance and institutional operating procedures.

The intended user pathway is straightforward: access HAKI through the restricted kiosk, submit a request for legal assistance, scan relevant documents where permitted, and have the information enter the same authorised case-management workflow used by advocates. The exact access, identity-verification, supervision and communication procedures must be agreed with the relevant prison authorities.

The kiosk is a significant part of HAKI's access-to-justice model because it explores how digital legal assistance can reach people who cannot reasonably be expected to use a personal device or ordinary online service while in custody.

**Current status:** feasibility and institutional engagement. This is not a completed prison pilot, operational prison service or approved prison-wide deployment. Hardware specifications and security components described here are design targets for feasibility and controlled implementation. Any testing or implementation is subject to relevant institutional approvals and agreed procedures.

## 3. Legal intelligence for advocates

The legal-intelligence layer is being developed for **authorised advocates and legal professionals**. It is intended to operate inside the advocate's authorised HAKI workspace, rather than requiring confidential case files to be transferred into a separate general-purpose AI service.

The proposed HAKI Evidence Intelligence Engine explores how AI can help advocates work through complex case material while preserving traceability to source evidence.

Its principal development capabilities are:

1. **Document Intelligence** — reading, classifying and extracting structured information from digital and scanned legal documents.
2. **Evidence Intelligence** — linking factual claims to source documents, pages or passages through a reviewable evidence ledger.
3. **Chronology and Contradiction Analysis** — organising events and identifying potential inconsistencies for human investigation.
4. **Kenyan Legal Research** — locating relevant legislation and judicial authorities with verifiable source references.
5. **Adversarial Review** — challenging preliminary analysis, identifying evidentiary gaps and surfacing alternative interpretations.

These capabilities are supported in the proposed architecture by an intelligence orchestrator, deterministic verification services and quality controls. This is a development direction; it should not be read as a statement that all components are already deployed, independently evaluated or production-ready.

## How the three capabilities connect

HAKI's digital platform, custodial kiosk model and advocate intelligence are designed to reinforce one another.

A person may enter the legal-assistance pathway through the online platform or, subject to institutional arrangements, through a controlled kiosk. Their request and permitted case information are managed within HAKI's shared case-management environment. An authorised advocate reviews the matter and, as the intelligence capabilities are developed and validated, may use source-linked analytical tools to examine selected case material.

This means the kiosk is not simply a computer placed in a prison, and AI is not a standalone product looking for a use case. Both are designed around the same objective: making legal assistance more reachable and strengthening the professional work that follows.

## The technical question

The technical challenge is how to make the full pathway dependable and safe: how can a person reach legal assistance in ordinary and custodial settings, while ensuring that the advocate receives usable information and can examine complex case material without losing the connection between an analytical claim and its source?

For the legal-intelligence component, general-purpose AI can produce fluent summaries, but fluency alone does not establish accuracy, completeness or evidentiary support. HAKI is exploring an evidence-grounded approach in which:
- Extracted facts and analytical claims are linked to identifiable source material.
- Original documents remain available for authorised professional review.
- Selected facts and references are checked using independent verification methods.
- Potential contradictions and gaps are presented as issues for investigation, not findings of fact.
- AI-generated material is clearly distinguished from verified source information.
- Advocates can correct, reject or disregard system outputs.

## Trust, privacy and human agency

Privacy, confidentiality and accountability apply across the digital platform, custodial kiosks and legal-intelligence workflows.

- **Role- and case-level authorisation:** users and services access only the information required for their role and task.
- **Kiosk session security:** shared devices must isolate each user's session and reliably clear authenticated access and session data.
- **Data minimisation:** only information necessary for an authorised purpose should be collected or processed.
- **Evidence traceability:** analytical claims should link to sources and be marked when they cannot be verified.
- **Professional accountability:** advocates remain responsible for legal interpretation, advice, strategy and decisions.
- **No autonomous determinations:** AI must not decide guilt, innocence, bail, sentencing, detention or other matters affecting liberty or legal rights.
- **Transparency and correction:** AI-supported material should be identifiable, reviewable and correctable.

Pseudonymisation is a risk-reduction measure, not anonymisation. Contextual details may still permit re-identification and must be assessed.

## Public-interest technology ambition

HAKI begins with the needs of people navigating Kenya's criminal justice system, including people in custodial settings, and the advocates serving them. Its wider ambition is to explore how digital access, secure custodial access and responsible legal intelligence can work together in resource-constrained justice systems.

The project intends to document its architecture, safeguards, evaluation methods and lessons in a form that can be inspected by other public-interest technologists, legal-aid organisations and researchers. Where safe, useful and appropriately licensed, reusable specifications and technical components may be released for others to adapt.

This repository is a public project showcase, not the production application codebase. It does not contain confidential client records, private case documents or production credentials. The status of each capability is documented separately so that implemented, developing and proposed work remains distinguishable.

## Developed by YOLARA

**Young Offenders Legal Aid and Reform Advocacy (YOLARA)** is a Kenyan non-profit organisation working to prevent the criminalisation of disadvantaged children and young people through access to justice, safe spaces and economic opportunities.

HAKI is YOLARA's digital justice innovation: making legal assistance more reachable, exploring secure access for people in custody, and equipping advocates with better information infrastructure.

---

*The person seeking justice gets a route to legal assistance. The advocate gets better tools to pursue justice.*
