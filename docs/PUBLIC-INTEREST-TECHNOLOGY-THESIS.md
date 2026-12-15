# Public-interest technology thesis
## Privacy-preserving legal intelligence as infrastructure for access to justice

## 1. The proposition

HAKI by YOLARA brings digital access to legal assistance and privacy-preserving legal intelligence together within one integrated digital justice platform.

People navigating the criminal justice system need a practical route to legal assistance. The advocates serving them need the information infrastructure to examine complex case material, trace evidence, research legal questions and prepare their work with care.

HAKI connects these needs.

Its digital justice infrastructure connects people seeking assistance with advocates through legal-assistance, document and case-management workflows. Its legal-intelligence infrastructure equips authorised advocates with tools to read, organise, compare, research and verify case information. Its trust and privacy infrastructure protects identity, governs access and preserves accountability across both.

The central proposition is that **access to justice requires both access to legal assistance and the information infrastructure that enables advocates to deliver it effectively.**

## 2. The structural problem

Access to justice is often framed as the ability to find a lawyer or obtain legal representation. That is essential, but the pathway is wider.

People face barriers in communicating their circumstances, submitting documents, travelling to legal-aid services, remaining connected to an advocate or understanding the progress of a matter. These practical barriers shape whether a person can meaningfully participate in the process.

The advocate then faces a different but connected challenge. Criminal matters involve charge documents, witness statements, police records, medical reports, hearing records, correspondence and other material spread across different formats. Establishing what happened, when it happened, who said what and which sources support a factual proposition requires careful review and comparison.

For advocates serving underserved communities, specialist research and evidence-management infrastructure is often limited. The result is a gap between having access to legal assistance and having the tools to work efficiently and rigorously with the information a case contains.

HAKI treats these as connected dimensions of the same justice problem. It connects the person seeking assistance to the advocate and connects the advocate to structured, evidence-grounded information.

## 3. Why general-purpose AI is insufficient for legal work

General-purpose AI summarises documents and generate plausible explanations. Legal work requires more than plausible language.

An advocate needs to establish:

- Which document supports a statement?
- Where does the relevant information appear?
- Is a quotation exact?
- Do different accounts describe an event differently?
- Was a date extracted correctly from a scanned page?
- Is a legal authority genuine, relevant and current?
- What information is missing or in conflict?
- Which statements come directly from a source, and which are interpretation?

A polished answer without these connections can create misplaced confidence. In criminal justice, that risk matters because information may influence decisions affecting liberty, legal rights and a person's future.

HAKI's approach places evidence traceability, verification and advocate review at the centre of legal intelligence. An analytical output is valuable not simply because it is fluent, but because a professional examines where it came from, what supports it and what remains uncertain.

## 4. The technical contribution: a two-stage Evidence Intelligence Engine

HAKI's Evidence Intelligence Engine separates preliminary understanding of a potential matter from full case intelligence after an advocate accepts representation.

### Stage 1 — Preliminary Case Assessment

An authorised document upload starts secure intake, extraction, OCR, identifier detection, contextual re-identification assessment, task-scoped pseudonymisation and privacy validation.

The **Case Intake and Assessment Agent** prepares an evidence-linked brief covering the nature of the matter, parties, allegations, procedural history, important dates, urgent issues, missing information and questions requiring clarification. Every factual statement links to the uploaded source document and page or passage.

The brief undergoes source checks and controlled server-side identity reconstruction before it reaches the authorised advocate. The advocate sees real names and identities and decides whether to accept representation, request more information, decline or refer the matter. Urgent issues are surfaced immediately.

### Stage 2 — Full Case Processing

After accepting representation, the advocate initiates full analysis through a dedicated **Full Case Processing** control in the advocate workspace.

HAKI prepares case-scoped pseudonymisation and contextual risk checks, then presents a privacy review. The advocate checks and approves or corrects the proposed pseudonymisation before external analytical processing begins.

Five specialised agents then analyse approved task-scoped pseudonymised material:

1. **Document Intelligence Agent** — classifies documents and structures extracted information with source references.
2. **Evidence Analyst Agent** — creates candidate factual propositions linked to supporting and contradicting source passages.
3. **Chronology and Contradiction Agent** — builds source-linked timelines and identifies potential inconsistencies.
4. **Kenyan Legal Research Agent** — retrieves traceable Kenyan legal authorities and connects research propositions to source material.
5. **Adversarial Review Agent** — challenges unsupported assertions, identifies alternative interpretations and surfaces evidential or legal gaps.

The Intelligence Orchestrator coordinates dependencies and processing. The Verification Engine checks quotations, source references, dates, arithmetic and legal citation metadata. The Quality Control Engine checks completeness and unresolved failures.

After analysis, verification and quality control, HAKI automatically reconstructs identities through a separate protected server-side service. The advocate-facing Evidence Ledger and workspace display real names and identities, source references, uncertainty and limitations.

### The Evidence Ledger

The Evidence Ledger is the shared provenance record across both stages. The preliminary view supports the representation decision. The full case ledger connects evidence propositions, supporting and contradicting material, chronology, legal research, adversarial observations, verification results and advocate annotations.

Every material analytical claim remains connected to the source material that supports, qualifies or contradicts it. Internal processing records retain case-scoped pseudonyms; advocates receive identity-resolved findings.

## 5. Privacy-preserving intelligence by design

Legal case material contains information that exposes a person's identity, circumstances and most sensitive experiences. Privacy is built into the processing architecture before information reaches an external AI provider.

Both stages use the same trusted privacy boundary:
- **Secure original storage:** original documents remain unchanged in private HAKI storage.
- **Trusted extraction:** text extraction and OCR preserve source-document, page and passage references.
- **Identifier detection:** direct identifiers and contextual re-identification risks are assessed.
- **Task-scoped pseudonymisation:** approved processing content uses consistent case-scoped tokens.
- **Privacy validation:** detection coverage, token consistency, contextual risk and preservation of evidential meaning are checked before external processing.
- **Identity separation:** the token-to-identity mapping remains in a separately protected vault unavailable to agents and external model providers.
- **Controlled reconstruction:** a separate server-side service resolves identities for the authorised advocate view.
- **Case isolation and access governance:** role, case and task permissions govern access throughout the platform.
- **Lifecycle controls:** source documents, extracted text, intermediate material and outputs follow retention and deletion rules.

Stage 1 uses privacy-validated pseudonymised content for preliminary assessment. Source checks and identity reconstruction finish before the preliminary brief reaches the advocate.

Stage 2 adds an explicit advocate privacy-review gate. The five analytical agents receive approved pseudonymised content only after the advocate checks and approves or corrects the proposed pseudonymisation.

Pseudonymisation reduces exposure; it does not equal anonymisation. Contextual details and combinations of facts remain part of the re-identification risk assessment.

## 6. Human agency, evidence integrity and accountability

HAKI strengthens professional legal work without transferring legal responsibility to an AI system.

The two stages have distinct triggers and purposes. Stage 1 begins after an authorised intake upload and prepares a source-linked, identity-resolved brief for the representation decision. Stage 2 begins only after an advocate accepts representation, initiates **Full Case Processing** and approves the privacy review.

Advocates examine the resulting outputs against source material, apply professional judgement, correct or reject findings and decide how information is used. Identity reconstruction takes place automatically before results reach the advocate; advocates do not work from pseudonym-only reports.

The system does not autonomously determine guilt, innocence, bail, detention, sentencing or other matters affecting liberty or legal rights. An analytical suggestion does not become a judicial finding or established fact.

The architecture reinforces human accountability through:
- Source-linked claims and visible evidence references.
- Clear distinctions between source material, allegation, inference and generated explanation.
- Visible uncertainty, missing information and failed checks.
- Advocate correction, annotation and review workflows.
- Records of representation decisions, processing approvals and review actions.
- Preservation of original documents and appropriate correction history.

People whose information is processed are rights-holders. Their privacy, dignity and ability to seek appropriate correction are central to the system's purpose.

## 7. Kenya as the starting point, wider relevance as the opportunity

HAKI is being developed in Kenya through YOLARA's work in access to justice. Its starting point is practical: people seeking legal assistance and advocates handling criminal justice matters.

The underlying technical challenges extend beyond one jurisdiction. Legal-aid environments in many settings face fragmented case information, limited access to specialist tools, sensitive records and the need to preserve professional accountability.

The approach is not to export one jurisdiction's legal rules or procedures into another. Legal research, court processes, institutional arrangements and data-protection obligations must remain jurisdiction-specific.

The transferable contribution is the infrastructure pattern: evidence-linked analysis, privacy-preserving processing, controlled professional workflows, independent verification and human accountability. That pattern informs other public-interest legal technology efforts while allowing local institutions and legal professionals to shape their own implementations.

## 8. Public-interest infrastructure, not merely a product feature

HAKI's contribution extends beyond the application itself. It is also the development and documentation of methods that public-interest technologists, legal-aid organisations and researchers can inspect, challenge and adapt.

Potentially reusable outputs include:

- A reference architecture for privacy-preserving legal intelligence.
- An evidence-ledger and source-provenance specification.
- Document-processing and pseudonymisation design patterns.
- Evaluation methods and synthetic legal case material.
- Verification and adversarial-review methods.
- Documentation of security boundaries, failure modes and governance.
- Software components where release is safe, lawful and appropriately licensed.

Openness must protect the people whose information the technology handles. The public repository documents the architecture, methods and development of HAKI; the production application, confidential case information, credentials and sensitive operational details remain governed separately.

The public-interest value lies in making useful knowledge reusable without exposing the people the technology exists to serve.

## 9. What meaningful success looks like

Success is not measured only by the number of AI features released or documents processed. It is measured by whether the infrastructure improves the quality and accessibility of legal work while preserving the safeguards on which that work depends.

Relevant measures include:

- Whether advocates trace analytical claims to the sources that support them.
- Whether missing, conflicting and unverified information is made visible.
- Whether document processing reduces avoidable information-handling friction.
- Whether pseudonymisation and case-isolation controls withstand security testing.
- Whether advocates understand, correct and reject AI-supported outputs.
- Whether people seeking assistance experience a more accessible and coherent legal-assistance pathway.
- Whether the documented methods are available for examination and adaptation by other public-interest teams.

These questions require structured evaluation, advocate participation and documented findings. Claims about accuracy, time savings and legal outcomes are grounded in measured evidence.

## 10. The thesis

Meaningful access to justice requires more than a digital intake channel and more than a powerful AI model.

It requires connected infrastructure that helps people reach legal assistance and equips advocates to work with complex information while preserving the evidence, privacy and human accountability on which justice depends.

HAKI brings these elements together: digital access for the person seeking justice, evidence-grounded intelligence for the advocate, and privacy and accountability controls governing the entire process.

**The person seeking justice gets access to an advocate. The advocate gets better tools to pursue justice.**

## 11. Related documentation

- [HAKI Reference Architecture](HAKI-REFERENCE-ARCHITECTURE.md)
- [Privacy-Preserving AI](PRIVACY-PRESERVING-AI.md)
- [Responsible AI Principles](RESPONSIBLE-AI-PRINCIPLES.md)
- [Technical Roadmap](TECHNICAL-ROADMAP.md)
- [Evidence Intelligence Engine](evidence-intelligence/README.md)
- [Platform Status](PLATFORM-STATUS.md)
