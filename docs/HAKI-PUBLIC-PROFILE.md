# HAKI by YOLARA
## Privacy-preserving AI infrastructure for access to justice

**Connecting people to justice. Equipping advocates with intelligence.**

HAKI is an integrated digital justice platform developed by **Young Offenders Legal Aid and Reform Advocacy (YOLARA)** in Kenya, founded on a conviction that should be fundamental to every society: justice must never be a privilege reserved for those who can afford to pursue it.

Yet, for millions of people, the distance between having a legal right and being able to exercise it is measured in the cost of a bus fare, a day's lost wages, the distance to the nearest legal-aid office or the absence of someone willing and able to listen.

For a family already struggling to make ends meet, seeking legal assistance can mean diverting money from food, rent or school fees to pay for transport. For a casual labourer, a day spent travelling to an office and waiting for assistance can mean a day's income lost, with no guarantee of being attended to. For someone living beyond the reach of major urban centres, geographical distance can become a barrier to legal representation. And for a person behind prison walls, the ability to understand their rights, access legal assistance and remain connected to an advocate can be constrained by the very environment in which they are held.

These are not merely inconveniences. They are structural barriers that determine who can seek justice, who can participate in it and, too often, who is left behind.

The injustice is not necessarily that rights do not exist. It is that the means to exercise them remain inaccessible to the people who need them most.

**HAKI exists to help close that gap.**

**Platform:** https://haki.yolara.org  
**Organisation:** https://www.yolara.org  
**Public project repository:** https://github.com/yolara254/haki-project

---

## Rethinking how legal assistance is delivered

Legal-aid services depend on human relationships, professional judgement and the trust between an advocate and a client. But the systems through which assistance is requested, information is collected, documents are reviewed and cases are prepared can impose significant demands on both sides.

For people seeking help, those demands may mean travel, time away from work, repeated visits and difficulty sharing important information. For advocates and grassroots legal-aid organisations, they can mean fragmented records, document-heavy files, limited research capacity and more administrative work competing with time for clients.

HAKI brings these parts of the legal-assistance journey into one connected digital environment. It is designed to make it easier to initiate a request for assistance, organise case information, explore controlled access in custodial settings and equip authorised advocates with better tools for working with complex legal material.

The aim is not to remove human engagement from legal assistance. It is to reduce the avoidable barriers around it—and strengthen the people doing the work.

## One platform. Three interconnected capabilities.

### 1. Digital access to justice

HAKI provides a digital entry point through which people can request legal assistance, submit relevant case information and supporting documents, and remain connected to the legal-assistance process without every interaction requiring a physical office visit.

The platform brings together structured intake, case records, private document handling and workflows for authorised advocates and administrators. This creates a more organised environment for receiving and managing requests for assistance.

Digital access does not guarantee representation or a particular legal outcome. It provides another route through which people can seek help and legal-aid organisations can organise their response.

### 2. Custodial digital access

For people in custody, access to legal information and communication channels may be constrained by institutional rules, limited connectivity and the absence of personal devices.

YOLARA is assessing a controlled kiosk model to explore how HAKI's digital legal-assistance capabilities could be made available within custodial environments. The feasibility work considers device lockdown, secure document scanning, restricted sessions, confidentiality, accessibility, connectivity, maintenance and institutional procedures.

The model is being explored with the realities of custodial settings in mind. It is not presented as an operational prison service or an approved prison-wide deployment. Any testing or implementation is subject to relevant institutional approvals and agreed procedures.

The underlying principle is that a person's need for legal assistance does not disappear at the prison gate. The challenge is to design access that is useful, secure and compatible with the responsibilities of custodial institutions.

### 3. Advocate intelligence and privacy-preserving AI

Legal representation is information-intensive. Advocates may need to examine lengthy case records, compare accounts, identify inconsistencies, trace events across documents, research applicable law and prepare arguments under demanding timelines.

HAKI is developing an AI-assisted legal intelligence environment for authorised advocates and legal professionals. Its proposed Evidence Intelligence Engine explores how AI can help professionals work through complex case material while preserving a reviewable connection between analytical claims and the underlying evidence.

The principal areas of development include:

- **Document intelligence:** Reading, classifying and extracting structured information from digital and scanned legal documents.
- **Evidence intelligence:** Linking factual claims to source documents, pages or passages through a reviewable evidence ledger.
- **Case chronology and contradiction analysis:** Organising events and surfacing potential inconsistencies for human investigation.
- **Kenyan legal research:** Helping locate relevant legislation and judicial authorities with source references that advocates can verify.
- **Adversarial review:** Challenging preliminary analysis, identifying evidentiary gaps and surfacing alternative interpretations.

These are development capabilities, not a claim that every component is already deployed, independently evaluated or production-ready. The purpose is to build legal intelligence around the demands of professional legal work—not simply to add a chatbot to a case-management system.

## Privacy is an architectural decision, not an afterthought

Criminal justice information is exceptionally sensitive. A person's identity, allegations, statements, legal history and supporting documents can expose them to serious risks if mishandled.

For HAKI, privacy is not a feature to be added after the product works. It is a design requirement that shapes how information is accessed, separated, processed and reviewed.

A defining part of the architecture is **pseudonymisation**: processing personal data in a way that separates direct identifiers from the case information used for a particular task. Within an authorised workflow, an individual may be represented by a pseudonymous reference such as `CLIENT_001`, rather than having their identity unnecessarily included in material sent for analysis.

The relationship between a pseudonymous reference and the person's actual identity is maintained separately through a controlled mapping mechanism. Access to that mapping is restricted to authorised processes.

This approach is supported by complementary safeguards:

- **Identity separation:** Direct identifiers are separated from the case information used for an authorised processing task.
- **Controlled re-identification:** The identity mapping is separately protected and available only through authorised processes.
- **Role- and case-based permissions:** Access to sensitive information is governed by defined roles and case-level authorisation.
- **Database-level controls:** Row-level security helps enforce access restrictions at the data layer.
- **Original record preservation:** Privacy-conscious processing is designed to avoid unnecessarily altering original case records.
- **Purpose limitation and data minimisation:** Processing should be limited to the authorised purpose and the information necessary for it.
- **Retention and deletion controls:** Sensitive information requires defined handling throughout its lifecycle.

Pseudonymisation is a risk-reduction measure, not anonymisation. Pseudonymised information remains personal data where re-identification is possible, including through contextual details. Its purpose is to reduce unnecessary exposure while preserving the ability of authorised professionals to work with the information required for legal representation.

The architecture therefore treats identity mapping, original documents and AI-processing workflows as distinct elements that must be governed together.

## Evidence-grounded intelligence. Human-led justice.

AI can help organise and analyse information, but fluent output is not proof of accuracy. In criminal legal work, an unsupported date, a misattributed statement, an inaccurate quotation or an overlooked contradiction can have serious consequences.

HAKI's technical direction is built around a central question:

**How can AI help legal professionals analyse complex criminal case information without losing the connection between an analytical claim and the actual evidence that supports it?**

The Evidence Intelligence Engine explores an evidence-grounded approach in which:

- Extracted facts and analytical claims are linked to identifiable source material.
- Original documents remain available for authorised professional review.
- Selected facts and references can be checked using independent verification methods.
- Potential contradictions and evidentiary gaps are presented as issues for investigation, not findings of fact.
- AI-generated material is distinguishable from source information and verified findings.
- Advocates can correct, reject or disregard system outputs.

The architecture also explores the use of an intelligence orchestrator, deterministic verification services and quality controls. These are part of the development direction and should not be mistaken for independently validated guarantees.

An AI system may identify a possible inconsistency between two statements. It cannot determine which statement is true. It may help locate legal authorities. It cannot remove the advocate's responsibility to verify their accuracy and applicability. It may organise complex case information. It cannot assume responsibility for the legal decisions that follow.

**HAKI is being built to strengthen the work of advocates, not to replace the judgement, accountability or professional responsibility that justice demands.**

## A connected technical architecture

HAKI's three capabilities are not independent products brought together under one name. They are connected parts of a shared digital justice infrastructure.

The client-facing environment provides an entry point for legal assistance and case information. The custodial model explores how controlled access could extend that environment into institutional settings. The advocate-facing environment is designed to bring case information, documentation and developing intelligence capabilities into the professional workflow.

Beneath these experiences, the platform brings together authentication, structured case management, private document handling, role- and case-level authorisation, and privacy-conscious processing.

The architecture is intended to govern not only who can access information, but also how information is used across different workflows. Pseudonymisation, identity mapping, source-document access and AI processing are treated as related but distinct responsibilities.

This is what makes the integration meaningful: the goal is not simply to place three interfaces under one brand, but to connect the stages of legal assistance while preserving appropriate boundaries around sensitive information.

## Human agency and safeguards

HAKI's development is guided by commitments that reflect the sensitivity of criminal justice work:

- **Professional accountability:** Advocates remain responsible for legal interpretation, advice, strategy and decisions.
- **No autonomous determinations:** AI is not intended to decide guilt, innocence, bail, sentencing, detention or other matters affecting liberty or legal rights.
- **Evidence traceability:** Analytical claims should be linked to sources and clearly distinguished when they cannot be verified.
- **Privacy by design:** Processing should be limited to authorised purposes and the minimum information required.
- **Security by design:** Access, storage and processing mechanisms must protect confidential case information.
- **Transparency and correction:** AI-supported material should be identifiable, reviewable and correctable.
- **Adversarial scrutiny:** Systems should expose weaknesses and alternative explanations, rather than merely reinforce an initial narrative.

These commitments are design requirements against which the platform's implementation and future evaluation should be assessed.

## Development status

HAKI has progressed beyond a conceptual proposal into product development. Its digital platform has reached beta, with workflows for authentication, legal-assistance intake, case records, document handling and authorised case management.

The legal-intelligence capabilities described in this profile are under development. Their inclusion describes the technical direction and intended functionality, not a representation that all capabilities are operational or independently evaluated.

The custodial kiosk model remains at the feasibility and institutional-engagement stage. It is not an operational prison service or an approved prison-wide deployment.

The project continues to develop its privacy and security architecture alongside its product capabilities, with particular attention to access controls, pseudonymisation, document handling and the responsible processing of sensitive case information.

HAKI's public project repository is a project showcase, not the production application codebase. It does not contain confidential client records, private case documents or production credentials. Project documentation should distinguish implemented, tested, developing and proposed capabilities so that readers can assess progress accurately.

## A wider vision for digital justice

HAKI is being developed in Kenya, but the challenges informing its design are not unique to Kenya. Across resource-constrained justice systems, legal-aid providers face growing demand, limited professional capacity, fragmented case information, geographical barriers and the difficulty of extending meaningful assistance to people in custody.

These conditions make the responsible application of technology particularly important.

HAKI seeks to contribute to a different model of legal-aid delivery: one in which digital access, secure information infrastructure and AI-assisted professional intelligence work together to strengthen the ability of legal-aid organisations to serve people who might otherwise remain beyond their reach.

Its wider ambition is to explore an adaptable approach to trustworthy AI infrastructure for legal work in resource-constrained settings—and to document the architecture, safeguards, evaluation methods and lessons in a form that public-interest technologists, legal-aid organisations and researchers can inspect.

Where safe, useful and appropriately licensed, reusable specifications and technical components may be released for others to adapt.

HAKI is not seeking to automate justice. It is seeking to make the infrastructure surrounding legal assistance more accessible, more intelligent and more responsive to the people it exists to serve.

Because having a right should mean having a meaningful opportunity to exercise it.

**HAKI is building towards a future in which the cost of seeking justice does not become another barrier to obtaining it, and where technology strengthens the people entrusted with making justice accessible.**

---

*The person seeking justice gets access to an advocate. The advocate gets better tools to pursue justice.*
