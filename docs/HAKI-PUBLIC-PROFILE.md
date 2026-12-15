# HAKI by YOLARA
## Digital access to justice. Better tools for advocates.

**Connecting people to justice. Equipping advocates with intelligence.**

HAKI is a digital legal-assistance platform built by **Young Offenders Legal Aid and Reform Advocacy (YOLARA)** in Kenya. It helps people seek legal assistance and gives advocates a shared digital environment for managing the work that follows.

Our starting point is practical. For a person living on a low income, travelling to a legal-aid office can mean spending money needed for another household expense. For someone who depends on casual work, taking a day off may mean losing the wages needed to feed their family — or risking the next day's work. People living outside Nairobi face the added cost and difficulty of distance.

Coming to seek legal assistance should not itself become a source of vulnerability. Access to justice should not depend on how deep a person's pockets are.

HAKI uses technology to reduce avoidable barriers for people seeking help and to support the advocates working with them. It brings together digital access to legal assistance, a developing model for custodial access and legal-intelligence capabilities being developed for authorised professionals.

**Platform:** https://haki.yolara.org  
**Organisation:** https://www.yolara.org  
**Project repository:** https://github.com/yolara254/haki-project

---

## The platform today

HAKI is a live digital platform supporting the legal-assistance process. Current workflows include:

- User registration and authentication.
- Legal-assistance requests and case intake.
- Structured case records and case-related information.
- Private case-document uploads and handling.
- Case events, hearing information and progress workflows.
- Advocate workspaces for assigned matters.
- Administrative case allocation and operational oversight.

The platform gives people a digital route to request assistance and share information, while helping authorised advocates and administrators manage matters. It can reduce avoidable journeys, although some consultations, prison visits and court appearances will still require in-person attendance.

HAKI does not guarantee that every request will result in representation or a particular legal outcome.

## Three connected areas of work

### 1. Digital access to legal assistance

People should be able to take important steps towards seeking legal help without every interaction requiring a journey to an office. HAKI supports online requests, information sharing and case-related workflows in one platform.

For people whose income depends on daily work, avoiding an unnecessary trip can matter. A day away from casual work may mean losing the wages a family relies on. For people outside Nairobi, digital access can also reduce the cost and difficulty of reaching a legal-aid organisation.

Digital access does not remove the need for every in-person meeting or court appearance. It provides another practical route into the legal-assistance process.

### 2. Access for people in custody

People in prison may not have personal phones or unrestricted internet access. YOLARA is assessing a secure kiosk model that could allow people in custody to access relevant HAKI services through a controlled facility-based device.

The work is focused on Nairobi Industrial Area Prison and remains at the feasibility and institutional-engagement stage. It is not yet an operational prison service, completed pilot or approved prison-wide deployment. Any testing or implementation will depend on institutional approval and agreed safeguards.

The kiosk is intended to connect to the same HAKI platform. It could make certain steps, such as requesting assistance or submitting documents, more accessible without depending on a physical visit for every interaction. It is not a replacement for necessary confidential consultations, prison visits or court processes.

### 3. Better tools for advocates

Grassroots legal-aid organisations often work with small teams and limited resources. Advocates may need to review lengthy documents, organise evidence and research legal issues without dedicated research teams or extensive administrative support.

YOLARA is developing privacy-conscious AI tools to help authorised advocates organise case material, examine evidence, build timelines, identify issues for further review and support Kenyan legal research. The aim is to extend the capacity of legal-aid teams and support careful preparation — not to replace advocates or their professional judgement.

## How document processing is intended to work

A key part of HAKI's development is an **automatic, upload-triggered document workflow**.

When a document is submitted through an authorised HAKI upload process, the intended design is for that upload to start the routine processing workflow automatically. An advocate should not have to download and re-upload the document or press a button to begin ordinary analysis.

The intended sequence is:

1. HAKI securely stores and registers the original document.
2. The system checks whether the document is correctly associated with a client, request or case. If the relationship is unclear, it is held in a restricted queue until properly associated.
3. The system extracts text and uses OCR for scanned pages where an approved service is configured.
4. Identifiers are detected and task-scoped pseudonymisation is applied within the trusted processing boundary before analytical model processing.
5. The orchestrator automatically schedules the relevant analytical work using the minimum necessary pseudonymised material.
6. Verification and quality checks run, and source-linked draft findings are added to the Evidence Ledger.
7. The authorised advocate can see the processing status and review, correct, annotate, reject or decide whether to use the findings.

The advocate's role is professional review and decision-making, not manually starting routine document processing. An advocate may request additional targeted analysis where needed, but that is separate from the normal upload-triggered workflow.

**This is the intended architecture and remains under development.** The live platform supports document uploads, but the full automated ingestion, pseudonymisation, agent orchestration, verification and Evidence Ledger workflow must not be assumed to be implemented or validated until confirmed in the platform status and through end-to-end testing.

## Privacy and professional responsibility

HAKI handles sensitive personal and legal information. Protecting that information is essential to the platform's design and development.

Our approach includes role- and case-appropriate access, confidentiality, secure document handling, data minimisation, pseudonymisation before approved model processing, source traceability and appropriate retention and deletion controls. Pseudonymisation reduces exposure of direct identifiers; it does not guarantee anonymity.

Advocates remain responsible for legal advice, interpretation, strategy and decisions. AI does not make decisions about a person's guilt, innocence, liberty or legal rights. AI-supported information must remain reviewable against original documents and authoritative legal sources.

## Project status

HAKI's workstreams are at different stages:

| Area | Current position |
| --- | --- |
| Digital legal-assistance platform | Live |
| Case and advocate workflows | Available within the platform |
| Automatic document ingestion and AI-supported analysis | Architecture and development; implementation and end-to-end validation required |
| Custodial kiosk | Feasibility and institutional engagement |
| Privacy-preserving legal intelligence | In development |

For more detail, see the [platform status](PLATFORM-STATUS.md), [technical roadmap](TECHNICAL-ROADMAP.md) and [reference architecture](HAKI-REFERENCE-ARCHITECTURE.md).

## About YOLARA

**Young Offenders Legal Aid and Reform Advocacy (YOLARA)** is a Kenyan non-profit organisation working to prevent the criminalisation of disadvantaged children and young people through access to justice, safe spaces and economic opportunities.

HAKI is YOLARA's digital justice platform: helping people reach legal assistance, exploring secure access for people in custody and equipping advocates with better tools to pursue justice.

---

*Access to justice should not depend on how deep your pockets are.*
