# Public-interest technology thesis
## Connected digital access, custodial access and privacy-preserving legal intelligence

## 1. The proposition

HAKI by YOLARA brings digital access to legal assistance, custodial access and privacy-preserving legal intelligence together within one integrated digital justice platform.

People navigating the criminal justice system need a practical route to legal assistance. The advocates serving them need the information infrastructure to examine complex case material, trace evidence, research legal questions and prepare their work with care.

HAKI connects these needs.

Its digital justice infrastructure connects people seeking assistance with advocates through legal-assistance, document and case-management workflows. Its custodial access work explores a controlled way to extend that same service into prisons and correctional facilities. Its legal-intelligence infrastructure equips authorised advocates with tools to understand potential matters and examine accepted cases. Trust and privacy infrastructure protects identity, governs access and preserves accountability across the entire process.

The central proposition is that **access to justice requires both a meaningful route to legal assistance and the information infrastructure that enables advocates to deliver it effectively.**

## 2. The human problem behind HAKI

Access to justice is often discussed in terms of laws, courts and legal rights. But for many families, the first barrier comes much earlier: getting to the person who can help.

A client may not have transport fare to visit a legal-aid office. Someone living outside Nairobi faces the additional cost and difficulty of distance. For a casual labourer, taking a day away from work means losing that day's wages — money the family relies on for food and other basic needs. In insecure work, an absence also carries the risk of losing future work or being replaced.

Coming to seek legal assistance should not itself become a source of financial vulnerability.

These pressures also affect grassroots legal-aid organisations. Physical prison visits consume advocates' time and money, especially when travel is frequent or distances are long. Small organisations work with limited budgets and teams. They do not always have dedicated researchers or the capacity to spend hours manually reviewing lengthy documents and legal authorities. Their clients still deserve careful preparation and thoughtful support.

HAKI is a response to these realities. It is not technology for its own sake. It is an effort to remove avoidable barriers between people and legal assistance while helping grassroots teams use their time and resources more effectively.

## 3. One platform, three connected capabilities

### Digital access to legal assistance

HAKI provides a structured digital pathway through which people request legal assistance, share relevant information and documents, and remain connected to case-related workflows.

The operational platform supports registration, legal-assistance requests, case intake, private document handling, case events and hearing information, advocate workspaces and administrative allocation.

Digital access does not remove the need for every physical meeting, prison visit or court appearance. It reduces journeys that are not necessary and makes the first step towards legal assistance more accessible.

### Custodial access through kiosks

For people in custody, the barriers are different but just as real. Personal phones and unrestricted internet access are often unavailable. Physical prison visits also require advocates to spend time and money travelling.

YOLARA has started exploring how HAKI kiosks extend the same digital legal-assistance service into prisons and correctional facilities. Feasibility testing has started at **Nairobi Industrial Area Remand Prison**.

The kiosk connects a person in custody to HAKI's existing legal-assistance intake and document-submission workflows through a controlled facility-based device. The work examines restricted device use, a locked-down browser, document scanning, session isolation, confidentiality and secure session teardown.

The kiosk complements confidential consultations, physical visits and court processes where the matter requires them. The work remains at feasibility and institutional-engagement stage; it is not an operational prison service, completed pilot or approved prison-wide deployment.

### Legal intelligence for advocates

Grassroots legal-aid organisations often work with small teams and limited resources. Advocates handle lengthy documents, evidence organisation and legal research alongside client-facing work. HAKI's Evidence Intelligence Engine is being developed to extend the capacity of these teams through document intelligence, evidence organisation, chronology and contradiction analysis, Kenyan legal research and adversarial review.

The purpose is to support careful preparation, not to replace advocates or transfer professional judgement to a machine.

## 4. The two-stage Evidence Intelligence Engine

HAKI separates preliminary understanding of a potential matter from full case intelligence after an advocate accepts representation.

### Stage 1 — Preliminary Case Assessment

When a person submits an authorised legal-assistance request and uploads documents, HAKI securely stores the originals and begins trusted extraction, OCR and privacy preparation.

The **Case Intake and Assessment Agent** prepares an evidence-linked brief explaining what the matter is about: the parties, allegations, procedural history, important dates, urgent issues, missing information and questions requiring clarification. Every factual statement links to the uploaded document and page or passage.

Sensitive information is protected before external AI processing. The preliminary assessment uses task-scoped pseudonymised content that has passed privacy validation. HAKI reconstructs identities through a separate protected server-side service before the brief reaches the advocate. The advocate sees actual names and identities, not pseudonyms.

The advocate reviews the brief and decides whether to accept representation, request further information, decline or refer the matter. Urgent issues are surfaced immediately and do not wait for the representation decision.

### Stage 2 — Full Case Processing

When an advocate accepts representation, the advocate starts detailed analysis using a dedicated **Full Case Processing** control in the advocate workspace.

HAKI prepares case-scoped pseudonymisation and presents a privacy review. The advocate checks and approves or corrects the proposed pseudonymisation before external analytical processing begins.

Five specialised agents then examine the approved pseudonymised material:

1. **Document Intelligence Agent** — classifies documents and structures extracted information.
2. **Evidence Analyst Agent** — identifies factual propositions and connects them to supporting and contradicting passages.
3. **Chronology and Contradiction Agent** — builds timelines and identifies inconsistencies across documents and accounts.
4. **Kenyan Legal Research Agent** — researches relevant Kenyan legislation and judicial authorities with traceable references.
5. **Adversarial Review Agent** — challenges unsupported assertions, identifies alternative interpretations and surfaces evidential or legal gaps.

The Intelligence Orchestrator coordinates their work. Independent Verification and Quality Control check source references, quotations, dates, legal citations and completeness. Once those checks finish, HAKI automatically reconstructs identities before findings reach the advocate-facing Evidence Ledger and workspace.

**Pseudonyms protect identities during AI processing. Advocates work with real names and identities, not pseudonym-only reports.**

## 5. Privacy-preserving intelligence by design

People using HAKI share sensitive information about their liberty, families and personal circumstances. Making access easier must never come at the expense of confidentiality, dignity or control.

Both intelligence stages use a common privacy boundary:
- Original documents remain unchanged in HAKI's private storage.
- Trusted extraction and OCR preserve document, page and passage references.
- Identifier detection assesses direct identifiers and contextual re-identification risks.
- Task-scoped pseudonymisation prepares the minimum necessary content for each analytical task.
- Privacy validation checks identifier coverage, token consistency, residual contextual risk and preservation of evidential meaning.
- Identity mappings remain in a separately protected vault.
- Analytical agents and external model providers never access the mapping vault.
- Controlled server-side identity reconstruction takes place before findings reach the advocate.
- Role-, case- and task-based permissions govern access and processing.

Pseudonymisation reduces exposure; it does not equal anonymisation. Contextual details and combinations of facts remain part of the re-identification risk assessment.

In Stage 2, the advocate reviews and approves or corrects the proposed pseudonymisation before the five analytical agents begin external processing. The advocate-facing result is identity-resolved.

## 6. Human agency, evidence integrity and accountability

HAKI strengthens professional legal work without transferring legal responsibility to an AI system.

Stage 1 prepares a source-linked brief for the representation decision. Stage 2 begins only after an advocate accepts representation, initiates **Full Case Processing** and approves the privacy review.

Advocates examine outputs against source material, apply professional judgement, correct or reject findings and decide how information is used. Identity reconstruction takes place automatically before results reach the advocate; advocates do not work from pseudonym-only reports.

Every factual statement and material analytical claim remains connected to source documents and relevant passages. The system distinguishes source-recorded facts, allegations, client-reported information, inference and unresolved questions. Verification and quality-control results remain visible.

AI does not autonomously determine guilt, innocence, bail, detention, sentencing or other matters affecting liberty or legal rights. An analytical suggestion does not become an established fact or judicial finding.

The people whose information is processed are rights-holders. Their privacy, dignity and ability to question or correct inaccurate information remain central to HAKI's purpose.

## 7. Kenya as the starting point, wider relevance as the opportunity

HAKI is being developed in Kenya through YOLARA's work in access to justice. Its starting point is practical: people seeking legal assistance and advocates handling criminal justice matters.

The underlying technical challenges extend beyond one jurisdiction. Legal-aid environments face fragmented case information, limited access to specialist tools, sensitive records and the need to preserve professional accountability.

The transferable contribution is the infrastructure pattern: connected access to legal assistance, privacy-preserving processing, source-linked analysis, controlled professional workflows, independent verification and human accountability. Legal research, court processes, institutional arrangements and data-protection obligations remain specific to each jurisdiction.

## 8. Public-interest infrastructure, not merely a product feature

HAKI's contribution extends beyond the application itself. Its public documentation makes the architecture, methods, safeguards and evaluation approach available for examination by public-interest technologists, legal-aid organisations and researchers.

Potentially reusable outputs include:
- A reference architecture for integrated digital justice and privacy-preserving legal intelligence.
- A two-stage case-intelligence workflow specification.
- An evidence-ledger and source-provenance model.
- Document-processing and pseudonymisation design patterns.
- Evaluation methods and synthetic legal case material.
- Verification and adversarial-review methods.
- Documentation of security boundaries, failure modes and governance.
- Software components where release is safe, lawful and appropriately licensed.

The public repository documents the architecture and development of HAKI. It is not the production application codebase and does not contain confidential client records, private case documents or production credentials.

## 9. What meaningful success looks like

Success is measured by whether the infrastructure improves access to legal assistance and the quality of legal work while preserving the safeguards on which that work depends.

Relevant measures include:
- Whether people complete intake and remain connected to legal assistance.
- Whether unnecessary travel and information-handling friction are reduced.
- Whether advocates trace analytical claims to the sources that support them.
- Whether missing, conflicting and unverified information is made visible.
- Whether privacy and case-isolation controls withstand testing.
- Whether advocates understand, correct and reject AI-supported outputs.
- Whether custodial access is practical, secure and institutionally appropriate.
- Whether the documented methods are available for examination and adaptation.

Claims about accuracy, time savings and legal outcomes are grounded in measured evidence.

## 10. The thesis

Meaningful access to justice requires more than a digital intake channel and more than a powerful AI model.

It requires connected infrastructure that helps people reach legal assistance, extends access into custodial settings and equips advocates to work with complex information while preserving evidence, privacy and human accountability.

**The person seeking justice gets access to an advocate. The advocate gets better tools to pursue justice.**

## 11. Related documentation

- [HAKI Reference Architecture](HAKI-REFERENCE-ARCHITECTURE.md)
- [Privacy-Preserving AI](PRIVACY-PRESERVING-AI.md)
- [Responsible AI Principles](RESPONSIBLE-AI-PRINCIPLES.md)
- [Technical Roadmap](TECHNICAL-ROADMAP.md)
- [Evidence Intelligence Engine](evidence-intelligence/README.md)
- [Platform Status](PLATFORM-STATUS.md)
