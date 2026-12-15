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

People may face barriers in communicating their circumstances, submitting documents, travelling to legal-aid services, remaining connected to an advocate or understanding the progress of a matter. These practical barriers shape whether a person can meaningfully participate in the process.

The advocate then faces a different but connected challenge. Criminal matters can involve charge documents, witness statements, police records, medical reports, hearing records, correspondence and other material spread across different formats. Establishing what happened, when it happened, who said what and which sources support a factual proposition requires careful review and comparison.

For advocates serving underserved communities, specialist research and evidence-management infrastructure may be limited. The result is a gap between having access to legal assistance and having the tools to work efficiently and rigorously with the information a case contains.

HAKI treats these as connected dimensions of the same justice problem. It connects the person seeking assistance to the advocate and connects the advocate to structured, evidence-grounded information.

## 3. Why general-purpose AI is insufficient for legal work

General-purpose AI can summarise documents and generate plausible explanations. Legal work requires more than plausible language.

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

HAKI's approach places evidence traceability, verification and advocate review at the centre of legal intelligence. An analytical output is valuable not simply because it is fluent, but because a professional can examine where it came from, what supports it and what remains uncertain.

## 4. The technical contribution: an Evidence Intelligence Engine

HAKI's Evidence Intelligence Engine brings specialist analytical capabilities together around a shared evidence record and controlled advocate workflow.

Its capabilities include:

### Document Intelligence
Classifies legal documents, extracts text from digital and scanned material, identifies candidate entities, dates and events, and preserves references to original documents and relevant passages.

### Evidence Analysis and Evidence Ledger
Organises candidate factual claims and links them to supporting, conflicting or qualifying source material. It distinguishes source content from extraction, inference and advocate annotation.

### Chronology and Contradiction Analysis
Builds source-linked event timelines and identifies potential inconsistencies across dates, sequences, attributions and accounts. It presents the underlying passages for professional examination.

### Kenyan Legal Research
Retrieves legislation and judicial authorities from identified legal sources, preserves citations and relevant passages, and distinguishes retrieved authority from generated explanation.

### Adversarial Review
Challenges preliminary analysis, surfaces assumptions, identifies evidentiary gaps and presents alternative interpretations.

### Verification and Quality Control
Checks quotations, source references, dates, calculations and citations where deterministic methods are available. It identifies missing support, failed checks and incomplete processing.

These capabilities work together through an intelligence orchestrator and an advocate review interface. Advocates can examine, correct, challenge, reject and decide whether to use the resulting material.

The Evidence Ledger is central to this contribution: it preserves the relationship between a claim and the evidence that supports, qualifies or contradicts it.

## 5. Privacy-preserving intelligence by design

Legal case material contains information that can expose a person's identity, circumstances and most sensitive experiences. Privacy must therefore be built into the processing architecture, not added as a final compliance step.

HAKI's privacy architecture combines:

- **Purpose-bound processing:** each analytical task has a defined legal purpose.
- **Data minimisation:** only information needed for the task is selected.
- **Pseudonymisation:** direct identifiers are replaced with task-appropriate references in material prepared for analytical processing.
- **Identity separation:** the relationship between pseudonymous references and actual identities is held in a separately protected mapping.
- **Controlled re-identification:** identity restoration occurs through a separately authorised server-side process.
- **Case isolation:** processing and retrieval remain within the authorised case context.
- **Access governance:** role, case and task permissions are enforced across the platform.
- **Lifecycle controls:** source documents, extracted text, intermediate material and outputs are governed through retention and deletion rules.

Original case records remain authoritative. Pseudonymisation creates a protected processing representation; it does not replace the source record. Contextual details are also considered because removing names alone does not necessarily prevent identification.

The result is an architecture in which privacy, identity separation and professional authorisation shape how legal intelligence works.

## 6. Human agency, evidence integrity and accountability

HAKI is designed to strengthen professional legal work, not to transfer legal responsibility to an AI system.

Routine document analysis is triggered automatically when a document is submitted through an authorised HAKI upload workflow; advocates do not need to initiate the standard processing pipeline. They examine the resulting outputs against source material, apply professional judgement, correct or reject findings and decide how information may be used. Advocates may request additional targeted analysis where needed. They remain responsible for legal advice, strategy and professional decisions.

The system does not autonomously determine guilt, innocence, bail, detention, sentencing or other matters affecting liberty or legal rights. It does not turn an analytical suggestion into a judicial finding or an established fact.

The architecture reinforces human accountability through:

- Source-linked claims and visible evidence references.
- Clear distinctions between source material, inference and generated explanation.
- Visible uncertainty, missing information and failed checks.
- Advocate correction, annotation and review workflows.
- Records of significant processing and review actions.
- Preservation of original documents and appropriate correction history.

People whose information is processed are rights-holders. Their privacy, dignity and ability to seek appropriate correction are central to the system's purpose.

## 7. Kenya as the starting point, wider relevance as the opportunity

HAKI is being developed in Kenya through YOLARA's work in access to justice. Its starting point is practical: people seeking legal assistance and advocates handling criminal justice matters.

The underlying technical challenges extend beyond one jurisdiction. Legal-aid environments in many settings face fragmented case information, limited access to specialist tools, sensitive records and the need to preserve professional accountability.

The approach is not to export one jurisdiction's legal rules or procedures into another. Legal research, court processes, institutional arrangements and data-protection obligations must remain jurisdiction-specific.

The transferable contribution is the infrastructure pattern: evidence-linked analysis, privacy-preserving processing, controlled professional workflows, independent verification and human accountability. That pattern can inform other public-interest legal technology efforts while allowing local institutions and legal professionals to shape their own implementations.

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

- Whether advocates can trace analytical claims to the sources that support them.
- Whether missing, conflicting and unverified information is made visible.
- Whether document processing reduces avoidable information-handling friction.
- Whether pseudonymisation and case-isolation controls withstand security testing.
- Whether advocates can understand, correct and reject AI-supported outputs.
- Whether people seeking assistance experience a more accessible and coherent legal-assistance pathway.
- Whether the documented methods can be examined and adapted by other public-interest teams.

These questions require structured evaluation, advocate participation and documented findings. Claims about accuracy, time savings and legal outcomes should be grounded in measured evidence.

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
