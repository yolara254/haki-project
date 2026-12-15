# HAKI by YOLARA
## Integrated digital justice infrastructure

**Connecting people to justice. Equipping advocates with intelligence.**

### Overview

HAKI is an integrated digital justice platform being developed by **Young Offenders Legal Aid and Reform Advocacy (YOLARA)** in Kenya. It is built around a simple belief: **access to justice should not depend on how deep a person's pockets are.**

For a low-income family, travelling to a legal-aid office can mean choosing between transport fare and another essential household expense. For someone who relies on casual work, taking a day to visit an office may mean losing that day's wages — money needed to feed a family. In insecure work, an absence can also mean losing the opportunity to work again. For people living outside Nairobi, where YOLARA's offices are based, distance adds another layer of cost and difficulty.

Coming to seek legal assistance should not itself become a source of vulnerability.

These realities are not limited to clients. Physical prison visits require advocates to spend time and money travelling. Grassroots organisations often work with small teams and limited budgets; they may not have dedicated legal researchers or the resources to conduct extensive research for every matter. Yet people seeking their help deserve careful attention, sound preparation and the best support the organisation can responsibly provide.

HAKI uses technology to respond to these connected challenges. It aims to make legal assistance easier to reach, explore secure access for people in custody, and equip advocates with tools that help them use limited time and resources more effectively.

### Three connected capabilities

1. **Digital access to legal assistance** — a structured platform through which people can request legal assistance, submit relevant information and engage with the legal-assistance process, reducing the need for avoidable physical office visits.
2. **Secure custodial access** — a controlled kiosk model being assessed to make the same HAKI service accessible to people in prison, where personal devices and unrestricted internet access may not be available.
3. **Advocate legal intelligence** — privacy-conscious, evidence-grounded AI capabilities in development to help authorised advocates organise, analyse, research and verify complex case information.

The three capabilities form one connected justice infrastructure. Digital access can reduce the cost and disruption of seeking help; custodial kiosks explore how that access can reach people in prison; and legal intelligence is intended to strengthen the advocate's ability to review and act on the information received.

**Platform:** https://haki.yolara.org  
**Organisation:** https://www.yolara.org  
**Public project repository:** https://github.com/yolara254/haki-project

---

## The problem HAKI addresses

Access to justice is often discussed in terms of laws, courts and legal rights. But for many people, the first barrier is more immediate: getting to someone who can help.

A client may not have money for a return journey to Nairobi. They may live far from our offices. They may be a casual labourer whose family depends on what they earn each day. Missing work to visit an office can mean no wages that day, difficulty meeting household needs, or even being replaced. A parent should not have to weigh the chance of getting legal help against the money needed to put food on the table.

A digital service cannot remove every barrier, and some matters will still require physical attendance. But where a request can be made, information shared or progress checked remotely, people should not have to make an expensive journey simply because that is the only available route.

For people in custody, access barriers take another form. Personal devices and unrestricted internet access may not be available, while physical visits can be costly and difficult to arrange.

The organisations providing assistance face their own constraints. Every prison visit uses time and resources that a small legal-aid team could otherwise spend on client work. Limited staffing can also mean limited capacity for legal research and detailed document review. Technology and AI offer an opportunity to extend that capacity — not to replace professional judgement, but to help advocates work more thoroughly with the resources available.

**HAKI responds to the whole pathway: making assistance easier to reach, extending access into custodial settings, and strengthening the people doing the legal work.**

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

The platform is intended to reduce avoidable travel and make it easier to take the first step, share information and remain connected to the legal-assistance process. It cannot replace every in-person consultation, court attendance or form of support, and it does not guarantee representation or a particular legal outcome.

## 2. Secure custodial access through kiosks

People in custody can face particular barriers to legal assistance. A person may not have a personal smartphone, unrestricted internet access or a practical way to submit supporting documents. A controlled kiosk could provide a structured access point without opening unrestricted access to the internet or unrelated device functions.

YOLARA is assessing a HAKI kiosk model focused on **Nairobi Industrial Area Prison**. The proposed kiosk connects to the same HAKI digital legal-assistance platform; it is not a separate legal service.

Physical prison visits can be important and may remain necessary. But they also require advocates to spend time and money travelling, which can be a significant burden for grassroots organisations with small teams and limited budgets. A secure kiosk could make certain steps — such as requesting assistance or submitting documents — easier to complete without relying on a physical visit for every interaction. It is intended to complement, not replace, necessary confidential consultations and in-person legal work.

The technical feasibility work considers:
- A managed Windows 11 Pro environment configured for restricted kiosk use.
- A touchscreen interface and locked-down browser limited to the intended HAKI workflow.
- Secure document scanning, with the Epson WorkForce DS-530 II identified as the scanner target.
- A local Scanner Bridge service to support controlled scanner communication.
- Session isolation, inactivity handling, sign-out and secure session teardown.
- Confidentiality, accessibility, connectivity, maintenance and institutional operating procedures.

The exact access, identity-verification, supervision and communication procedures must be agreed with the relevant prison authorities.

**Current status:** feasibility and institutional engagement. This is not a completed prison pilot, operational prison service or approved prison-wide deployment. Hardware specifications and security components described here are design targets for feasibility and controlled implementation. Any testing or implementation is subject to relevant institutional approvals and agreed procedures.

## 3. Legal intelligence for advocates

Grassroots legal-aid organisations often have to do more with less. A small team may be handling multiple matters without a dedicated researcher, extensive administrative support or the time to manually search every lengthy document and legal authority. The answer cannot be to accept lower standards for people who already face barriers to justice.

HAKI is therefore developing an AI-supported legal-intelligence layer for **authorised advocates and legal professionals**. The purpose is to help advocates use their time more effectively and strengthen the quality of case preparation — not to replace lawyers, provide autonomous legal advice or make decisions about people's rights and liberty.

The proposed HAKI Evidence Intelligence Engine explores how AI can help advocates:
1. **Document Intelligence** — read, classify and extract structured information from digital and scanned legal documents.
2. **Evidence Intelligence** — link factual claims to source documents, pages or passages through a reviewable evidence ledger.
3. **Chronology and Contradiction Analysis** — organise events and identify potential inconsistencies for human investigation.
4. **Kenyan Legal Research** — locate relevant legislation and judicial authorities with verifiable source references.
5. **Adversarial Review** — challenge preliminary analysis, identify evidentiary gaps and surface alternative interpretations.

These capabilities are supported in the proposed architecture by an intelligence orchestrator, deterministic verification services and quality controls. This is a development direction; it should not be read as a statement that all components are already deployed, independently evaluated or production-ready.

The ambition is practical: help a small team work with greater reach and consistency, so that a client's access to careful preparation and research is not determined solely by the size of the organisation's budget.

## How the three capabilities connect

A person may enter the legal-assistance pathway through the online platform or, subject to institutional arrangements, through a controlled kiosk. Their request and permitted case information are managed within HAKI's shared case-management environment. An authorised advocate reviews the matter and, as the intelligence capabilities are developed and validated, may use source-linked analytical tools to examine selected case material.

The goal is not to eliminate every office visit, prison visit or face-to-face consultation. It is to reduce journeys that are not necessary, make access more practical for people with limited means, and allow advocates to devote more of their scarce time to legal work and client needs.

## The technical question

The technical challenge is how to make the full pathway dependable and safe: how can a person reach legal assistance without unnecessary cost or disruption, including in custodial settings, while ensuring that advocates receive usable information and can examine complex case material without losing the connection between an analytical claim and its source?

For the legal-intelligence component, general-purpose AI can produce fluent summaries, but fluency alone does not establish accuracy, completeness or evidentiary support. HAKI is exploring an evidence-grounded approach in which:
- Extracted facts and analytical claims are linked to identifiable source material.
- Original documents remain available for authorised professional review.
- Selected facts and references are checked using independent verification methods.
- Potential contradictions and gaps are presented as issues for investigation, not findings of fact.
- AI-generated material is clearly distinguished from verified source information.
- Advocates can correct, reject or disregard system outputs.

## Trust, privacy and human agency

People using HAKI may be sharing sensitive information about their liberty, families and personal circumstances. Making access easier must not come at the expense of confidentiality, dignity or control.

Privacy, confidentiality and accountability apply across the digital platform, custodial kiosks and legal-intelligence workflows:
- **Role- and case-level authorisation:** users and services access only the information required for their role and task.
- **Kiosk session security:** shared devices must isolate each user's session and reliably clear authenticated access and session data.
- **Data minimisation:** only information necessary for an authorised purpose should be collected or processed.
- **Evidence traceability:** analytical claims should link to sources and be marked when they cannot be verified.
- **Professional accountability:** advocates remain responsible for legal interpretation, advice, strategy and decisions.
- **No autonomous determinations:** AI must not decide guilt, innocence, bail, sentencing, detention or other matters affecting liberty or legal rights.
- **Transparency and correction:** AI-supported material should be identifiable, reviewable and correctable.

Pseudonymisation is a risk-reduction measure, not anonymisation. Contextual details may still permit re-identification and must be assessed.

## Public-interest technology ambition

HAKI begins with a practical conviction: a person's ability to seek legal assistance should not depend on whether they can afford transport, lose a day's wages, travel to Nairobi or access a well-resourced legal organisation.

Its wider ambition is to explore how digital access, secure custodial access and responsible legal intelligence can help grassroots legal-aid organisations extend their reach while protecting the people who rely on them.

The project intends to document its architecture, safeguards, evaluation methods and lessons in a form that can be inspected by other public-interest technologists, legal-aid organisations and researchers. Where safe, useful and appropriately licensed, reusable specifications and technical components may be released for others to adapt.

This repository is a public project showcase, not the production application codebase. It does not contain confidential client records, private case documents or production credentials. The status of each capability is documented separately so that implemented, developing and proposed work remains distinguishable.

## Developed by YOLARA

**Young Offenders Legal Aid and Reform Advocacy (YOLARA)** is a Kenyan non-profit organisation working to prevent the criminalisation of disadvantaged children and young people through access to justice, safe spaces and economic opportunities.

HAKI is YOLARA's digital justice innovation: making legal assistance more reachable, exploring secure access for people in custody, and helping advocates make the most of limited time and resources.

---

*Access to justice should not depend on how deep your pockets are.*
