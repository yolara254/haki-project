# HAKI responsible AI principles

## 1. Purpose

HAKI applies artificial intelligence to strengthen access to justice and equip legal professionals with better ways to examine, organise, research and verify complex case information.

Responsible AI is a governing part of HAKI's architecture. It shapes how information is selected and processed, how analytical outputs are produced, how evidence is represented, how privacy is protected and how advocates exercise professional judgement.

These principles apply across the HAKI digital justice platform and its legal-intelligence environment. They guide system design, development, evaluation, deployment and use.

HAKI's central position is that **AI should strengthen the capacity of people and institutions to pursue justice, while preserving human agency, privacy, evidentiary integrity and accountability.**

## 2. Human agency and professional accountability

AI supports legal work; it does not assume the responsibilities of an advocate, judicial officer or other authorised decision-maker.

- Advocates retain responsibility for legal interpretation, advice, strategy and decisions.
- AI-generated analysis is subject to professional examination and judgement.
- Advocates can inspect, question, correct, reject or disregard AI-supported outputs.
- The system makes source material, uncertainty and verification results available for review.
- Responsibility for a legal decision remains with the human professional or institution authorised to make it.

HAKI does not use AI as an autonomous decision-maker on guilt, innocence, sentencing, bail, detention, release, legal eligibility or any other determination affecting liberty or legal rights.

## 3. Privacy and data protection

Personal and case information is processed for defined legal-assistance and authorised professional purposes.

- Collect and process only information relevant to the authorised task.
- Apply role-based and case-level access controls.
- Protect original case documents and records within the authorised case environment.
- Apply pseudonymisation to separate direct identifiers from material used for analytical processing.
- Keep identity mappings separately protected and restrict re-identification to authorised server-side processes.
- Exclude identity mappings, credentials and unnecessary personal information from ordinary model inputs.
- Apply retention, deletion, backup and incident-handling controls across source documents and derived information.

Privacy is considered throughout the information lifecycle, including intake, extraction, processing, storage, review, sharing, retention and deletion.

## 4. Evidence integrity and source traceability

Legal intelligence must remain connected to the material on which it relies.

- Analytical claims should identify the source documents and relevant page, passage or other location references where available.
- The system distinguishes source content, extracted information, inference, interpretation and advocate annotation.
- Original documents remain authoritative; generated summaries and extracted text do not replace them.
- Missing, conflicting or insufficient evidence is surfaced rather than filled with invented facts.
- Quotations and legal citations are checked against their underlying sources.
- Potential contradictions are presented as issues for examination, not automatic findings of dishonesty or wrongdoing.
- Analytical outputs preserve enough processing and review context to support examination and correction.

The governing standard is that an advocate must be able to examine the evidentiary basis of material produced by HAKI.

## 5. Accuracy, reliability and uncertainty

AI-supported outputs must be assessed against the task they are designed to support.

- Evaluate document extraction, OCR, information classification, chronology, contradiction analysis and legal research as distinct capabilities.
- Check outputs against original documents and authoritative legal sources.
- Distinguish verified information from generated explanation, inference or suggestion.
- Make uncertainty, missing information, low-confidence extraction and incomplete processing visible.
- Do not present a failed or partial task as a completed result.
- Correct identified errors and preserve appropriate records of material corrections.
- Monitor recurring error patterns and address their causes in system design and operation.

A fluent or persuasive response is not evidence of accuracy. Reliability depends on source examination, appropriate verification and professional review.

## 6. Fairness and equal treatment

HAKI serves people whose ability to access legal assistance may already be constrained by economic, geographical, linguistic, educational or custodial circumstances. AI-supported workflows must not deepen those barriers.

- Assess performance across document formats, scan quality, languages, writing styles and levels of literacy.
- Consider how incomplete, handwritten, poorly scanned or translated documents affect extraction and analysis.
- Identify patterns of error that could disadvantage particular users or affect the treatment of their cases.
- Avoid treating missing information, language variation or document quality as evidence against a person.
- Provide accessible workflows and clear ways for people and advocates to correct inaccurate information.
- Review system outputs for unsupported assumptions, stereotypes and irrelevant personal characteristics.

Fairness requires attention to both model behaviour and the conditions in which people encounter the justice system.

## 7. Transparency and explainability

People using HAKI and professionals relying on its outputs should be able to understand the role AI played in producing information.

- Identify AI-generated, AI-transformed and human-authored material.
- Explain the task performed and the source material used.
- Provide source references for factual and evidentiary claims.
- Distinguish retrieved legal authority from generated summaries or explanations.
- Make relevant processing status, uncertainty and verification results visible.
- Preserve a record of significant human review, correction and approval actions.

Transparency is practical: it enables advocates to inspect how information was produced and decide whether it can be relied upon.

## 8. Security and misuse prevention

AI capabilities operate within HAKI's wider security architecture.

- Enforce authorisation at the server and data layers.
- Isolate case information and prevent cross-case retrieval or disclosure.
- Keep model credentials and privileged service keys server-side.
- Treat uploaded documents and their contents as untrusted input.
- Prevent instructions embedded in documents from overriding system controls or authorised task instructions.
- Restrict access to identity mappings, source documents and analytical outputs.
- Minimise sensitive information in application logs and operational telemetry.
- Record significant processing and access events for accountability.
- Provide clear failure states and safe handling of incomplete or interrupted tasks.

AI capabilities must not weaken existing application security, case permissions or confidentiality boundaries.

## 9. Human review and correction

Human review is part of the legal-intelligence workflow, not an afterthought.

Advocates must be able to:

- Examine AI-supported claims alongside their source material.
- Review extracted text and OCR results against the original document.
- Challenge assumptions and request alternative analysis.
- Correct inaccurate or incomplete information.
- Reject unsupported conclusions and irrelevant outputs.
- Decide whether and how information is used in legal work.

Corrections should be reflected in the relevant workflow with appropriate traceability. An AI-generated output does not become authoritative merely because it appears in the platform.

## 10. Prohibited uses

HAKI's AI capabilities are not to be used to:

- Make autonomous determinations of guilt, innocence or criminal responsibility.
- Decide whether a person should be arrested, detained, released, granted bail or sentenced.
- Replace an advocate's professional judgement or a court's legal authority.
- Generate fabricated evidence, witness accounts, legal authorities or source references.
- Present speculation as established fact.
- Infer criminality, credibility or dangerousness from protected characteristics, personal circumstances or unsupported behavioural profiling.
- Expose, sell or repurpose confidential case information for unrelated purposes.
- Circumvent case permissions, confidentiality obligations or institutional safeguards.

## 11. Evaluation and continuous improvement

Responsible AI requires continuing examination of system performance and its effects in legal workflows.

Evaluation should consider:

- Accuracy of document reading, OCR and structured extraction.
- Completeness and fidelity of source references.
- Reliability of chronology and contradiction analysis.
- Accuracy and traceability of legal research.
- Performance across different document formats and language conditions.
- Privacy risks, including missed identifiers and contextual re-identification.
- Case isolation, access control and resistance to malicious document content.
- The clarity and usefulness of uncertainty, error and verification states.
- Advocate experience, correction patterns and practical impact on legal workflows.

Evaluation findings should inform design changes, safeguards, release decisions and ongoing monitoring. Significant changes to models, prompts, retrieval sources or processing workflows require appropriate review.

## 12. Governance and accountability

Responsible AI is a shared governance responsibility across the people who design, operate, supervise and use HAKI.

- **YOLARA:** provides organisational oversight of HAKI's purpose, governance and responsible use.
- **Technical administrators:** maintain platform security, access controls, service configuration and technical safeguards within their authority.
- **Advocates:** exercise professional judgement, review AI-supported material and determine its use in legal work.
- **System operators and developers:** maintain processing integrity, document material changes and address identified technical risks.
- **Authorised reviewers:** examine relevant system activity, quality findings and incidents within their assigned responsibilities.

Material errors, privacy incidents, unauthorised access and other significant risks require appropriate escalation, investigation, remediation and documentation.

## 13. Relationship to HAKI's architecture

These principles are implemented through HAKI's connected digital justice, legal intelligence and trust-and-privacy layers.

- [HAKI Reference Architecture](HAKI-REFERENCE-ARCHITECTURE.md) describes the system components and their relationships.
- [Privacy-Preserving AI](PRIVACY-PRESERVING-AI.md) describes pseudonymisation, identity separation, secure processing and evidence-grounded intelligence.
- [Platform Status](PLATFORM-STATUS.md) records the current status of platform capabilities.

Together, these documents establish the technical architecture, privacy model, responsible-use standards and implementation picture for HAKI.
