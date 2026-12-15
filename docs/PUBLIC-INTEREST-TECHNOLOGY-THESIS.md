# Public-interest technology thesis
## Building privacy-preserving, evidence-grounded legal intelligence for access to justice

## 1. The proposition

HAKI by YOLARA is exploring how digital access to legal assistance and trustworthy AI infrastructure for advocates can be brought together within one connected platform.

The proposition is straightforward: people navigating the criminal justice system need a practical route to legal assistance, and the advocates serving them need the tools and information infrastructure to work effectively with complex case material.

HAKI is being developed to address both needs. Its digital justice layer connects people seeking assistance with advocates through legal-assistance and case-management workflows. Its emerging legal-intelligence layer is designed to help authorised advocates read, organise, compare, research and verify case information through privacy-preserving, evidence-grounded AI assistance.

The aim is not to automate justice or replace legal professionals. It is to strengthen the conditions under which people can access meaningful legal support.

## 2. Why access to legal assistance is only part of the challenge

Access to justice is often discussed in terms of whether a person can find a lawyer or obtain legal representation. That is essential, but it is not the whole problem.

People may struggle to communicate their circumstances, submit documents, remain connected to their advocate or understand the progress of a matter. These practical barriers can make the path to legal assistance difficult to navigate.

Once a matter reaches an advocate, another challenge becomes visible. Criminal cases can involve multiple statements, police records, charge documents, witness accounts, hearing records and other materials. Information may be fragmented across formats and documents. Reviewing, comparing and verifying that material takes time and careful attention.

For advocates serving underserved communities, access to specialised research and evidence-management infrastructure may be limited. A platform that only collects requests and stores documents does not address this information burden.

HAKI therefore treats access to legal assistance and the advocate's ability to work with case information as connected parts of the same justice pathway.

## 3. Why general-purpose AI is not enough

General-purpose AI systems can summarise text and generate plausible explanations. But a fluent response is not proof that a factual claim is accurate, complete or supported by the case record.

In legal work, important questions include:
- Which document supports this statement?
- Where in the document does the information appear?
- Is the quoted passage exact?
- Do two accounts describe the same event differently?
- Is a date extracted correctly from a scanned page?
- Is a legal authority genuine, current and relevant?
- What information is missing?
- Which parts are source facts, and which are model-generated interpretation?

A system that produces a polished summary without answering these questions can create misplaced confidence. The risk is particularly serious where people face criminal proceedings and where legal decisions can affect liberty and fundamental rights.

HAKI's technical direction starts from this limitation. AI-generated analysis should remain connected to the underlying evidence, its uncertainties and the professional who must review it.

## 4. Evidence-grounded intelligence as the technical contribution

The proposed HAKI Evidence Intelligence Engine is centred on an evidence ledger.

The ledger is intended to connect each candidate factual claim to the source document, page or passage from which it was extracted or inferred. It should distinguish direct source content from interpretation, identify conflicting or missing support and preserve a reviewable history of corrections.

Around this foundation, HAKI is exploring several specialised capabilities:
- Document intelligence for classification, OCR and structured extraction.
- Evidence analysis for source-linked claims.
- Chronology reconstruction and potential contradiction identification.
- Jurisdiction-specific legal research with verifiable references.
- Adversarial review to challenge preliminary interpretations.
- Independent verification for quotations, dates, calculations, citations and source references.

The system is intended to combine AI assistance with deterministic checks and human review. A second AI model agreeing with a first model is not, by itself, independent verification.

Potential contradictions should be presented as issues for investigation, not findings of dishonesty. Analytical outputs should expose uncertainty and missing evidence rather than fill gaps with invented detail.

## 5. Privacy and professional authorisation by design

HAKI's legal-intelligence infrastructure is intended for authorised advocates and legal professionals, not as a client-facing autonomous legal adviser.

The intelligence layer should work inside the advocate's permitted HAKI workspace. It should use existing case and document references and process only the information needed for a defined, authorised task.

The privacy design direction includes:
- Role- and case-level authorisation.
- Purpose limitation and data minimisation.
- Task-scoped pseudonymisation where appropriate.
- Separate protection of identity-to-token mappings.
- Secure handling of original documents and extracted material.
- Case-isolated processing and retrieval.
- Restricted logging and controlled retention.
- Traceable processing and advocate review.

Pseudonymisation reduces exposure of direct identifiers but is not anonymisation. Contextual information may still identify a person. Privacy risk therefore has to be assessed across the entire workflow, not treated as solved by replacing names with tokens.

## 6. Human agency and accountability

The purpose of HAKI's AI infrastructure is to strengthen the work of advocates, not to make legal decisions on their behalf.

The system must not autonomously determine guilt, innocence, bail, sentencing, detention or other matters affecting liberty or legal rights. It must not present AI-generated analysis as a judicial finding, a verified fact or a substitute for legal advice.

Advocates remain responsible for reviewing source documents, assessing reliability, applying professional judgement and deciding whether or how to use analytical material. They should be able to correct, reject or disregard system outputs.

People whose information is processed must be treated as rights-holders, not merely as data subjects or inputs to a model. Their privacy, dignity, agency and access to appropriate correction mechanisms matter throughout the design.

## 7. Why begin in Kenya, and why the work may travel

HAKI is being developed in Kenya through YOLARA's work in access to justice. The starting point is a concrete service context: people seeking legal assistance and advocates handling criminal justice matters.

The technical challenges are not unique to one jurisdiction. Resource-constrained legal-aid environments elsewhere may also face fragmented case information, limited access to specialised tools, sensitive records and the need to preserve professional accountability.

HAKI does not assume that one legal system's workflows can simply be copied into another. Legal research, procedural rules, institutional arrangements and data-protection obligations are jurisdiction-specific. The potentially reusable contribution is the underlying approach: evidence-linked analysis, privacy-preserving processing, controlled professional workflows, independent verification and human accountability.

## 8. Public-interest infrastructure, not just a product feature

The long-term ambition is to document an approach that other public-interest technologists, legal-aid organisations and researchers can inspect, challenge and adapt.

Potential reusable outputs include:
- A reference architecture for privacy-preserving legal intelligence.
- An evidence-ledger and provenance specification.
- Synthetic test cases and evaluation methods.
- Verification and adversarial-review design patterns.
- Documentation of security boundaries, limitations and failure modes.
- Software components where release is safe, lawful and appropriately licensed.

Openness must be deliberate. The public repository is a project showcase, not the production application codebase. No client records, private case documents, credentials or sensitive operational details should be published. A public-interest contribution should make useful methods reusable without exposing the people the technology is meant to serve.

## 9. What success should mean

Success should not be measured only by the number of AI features shipped or documents processed.

Relevant questions include:
- Can advocates trace an analytical claim to the source that supports it?
- Does the system clearly expose missing, conflicting or unverified information?
- Can it reduce avoidable information-handling friction without creating new risks?
- Are privacy and case-isolation controls effective under adversarial testing?
- Can advocates understand, correct and reject AI-supported outputs?
- Do people seeking assistance experience a more accessible and coherent pathway?
- Can other public-interest teams learn from and adapt the documented approach?

These questions require evaluation. HAKI should publish measured findings and limitations rather than make unsupported claims about accuracy, time savings or legal outcomes.

## 10. The thesis

HAKI's central thesis is that meaningful access to justice requires more than a digital intake channel and more than a powerful AI model.

It requires connected infrastructure that helps people reach legal assistance and equips advocates to work with complex information while preserving the evidence, privacy and human accountability on which justice depends.

**The person seeking justice gets access to an advocate. The advocate gets better tools to pursue justice.**
