# Privacy-preserving AI for legal intelligence

## 1. Purpose

HAKI brings privacy-preserving information processing into digital access to justice. Its AI architecture is designed to help authorised advocates work with complex legal documents and case information while maintaining confidentiality, source traceability and professional control.

Legal case material can contain identity numbers, names, addresses, contact details, allegations, witness accounts, medical information and other highly sensitive information. Processing this material requires more than removing names before sending a document to an AI model. It requires controls over the entire information lifecycle: what is selected, how it is prepared, what is processed, where identity information is held, how outputs are checked and who can access the results.

HAKI addresses these requirements through five connected principles:

- **Pseudonymisation by design:** separate direct identity information from material used for analytical processing.
- **Purpose-bound processing:** select only the information required for an authorised legal task.
- **Evidence-grounded intelligence:** maintain a traceable relationship between analytical outputs and original source material.
- **Advocate control:** place legal professionals in charge of initiating, reviewing and using AI-supported work.
- **Layered security:** enforce access, isolation and lifecycle controls across application, database, storage and processing services.

The digital legal-assistance and case-management platform provides the shared case environment. AI-assisted document and case-intelligence capabilities build on that foundation within authorised advocate workflows. Current capability status is recorded in [Platform Status](PLATFORM-STATUS.md).

## 2. Privacy-preserving processing model

HAKI's processing model separates the identity of the person from the case information required for a defined analytical task.

The workflow is:

1. **Authorised case selection** — an advocate selects a case and initiates a specific task within their permitted case workflow.
2. **Permission validation** — server-side controls confirm the advocate's access to the case, documents and requested operation.
3. **Task-scoped document selection** — the system identifies the minimum relevant source material for the task.
4. **Document preparation** — digital text and OCR output are prepared for analysis, retaining references to the original documents and relevant page or passage locations.
5. **Identifier detection** — direct identifiers in the selected material are identified for pseudonymisation.
6. **Pseudonymisation** — direct identifiers are replaced with task-appropriate references, such as `CLIENT_001`, `WITNESS_001` or `OFFICER_001`.
7. **Controlled analysis** — the pseudonymised material enters the authorised processing workflow. Identity mappings remain separate from ordinary model inputs.
8. **Output validation** — extracted information and analytical claims are checked against source material and relevant verification rules.
9. **Advocate review** — the advocate examines the output, its supporting sources, uncertainty and unresolved issues before deciding how to use it.

Each stage has a defined responsibility. A permission failure, incomplete document extraction or failed verification must be visible in the workflow and must not be presented as a complete analytical result.

## 3. Pseudonymisation and identity separation

**Pseudonymisation is a central privacy control in HAKI.** It allows case information to be organised and analysed using consistent references without routinely exposing the person's direct identity to analytical processing.

### 3.1 Identifier replacement

The preparation process identifies direct identifiers such as:

- Names and aliases.
- National identity and other personal identification numbers.
- Telephone numbers and email addresses.
- Residential and postal addresses.
- Direct case identifiers where disclosure is unnecessary for the task.
- Other unique personal references contained in documents.

Where appropriate, these identifiers are replaced with stable, task-appropriate tokens. For example:

| Source information | Pseudonymous reference |
| --- | --- |
| Name of the client | `CLIENT_001` |
| Name of a witness | `WITNESS_001` |
| Name of an investigating officer | `OFFICER_001` |
| Name of another person connected to the matter | `PERSON_001` |

Tokens preserve the ability to distinguish people and connect references within an authorised task. They do not disclose the person's actual identity.

### 3.2 Separate identity mapping

The relationship between a pseudonymous token and the actual identity is held in a separately protected identity mapping.

The separation establishes distinct information boundaries:

- **Original case records:** the authoritative case information and source documents.
- **Pseudonymised processing material:** the task-specific representation used for analytical processing.
- **Identity mapping:** the protected relationship between pseudonymous references and actual identities.
- **Analytical outputs:** extracted information, evidence-linked claims and reports produced for advocate review.

Ordinary model inputs contain the pseudonymised processing material, not the identity mapping. The mapping is accessed only through a separately authorised server-side process when the identity is required for legitimate legal work.

Pseudonymisation does not rewrite or replace original case records. It creates a controlled representation for processing while preserving the original source for professional review.

### 3.3 Contextual identification

Removing names alone is not sufficient. A person's identity may still be inferred from a combination of details, including a precise location, family relationship, unusual event, occupation, date or distinctive narrative.

HAKI's processing approach therefore considers contextual details as well as direct identifiers. The information selected for a task is minimised, and unnecessary identifying context is excluded or generalised where this can be done without undermining the legal purpose.

## 4. Evidence-grounded legal intelligence

Privacy protection must not break the connection between an analytical output and the evidence on which it depends.

HAKI's legal-intelligence architecture maintains source references throughout document processing and analysis. Extracted text and AI-supported interpretations remain linked to the original document and, where available, the relevant page, paragraph or passage.

The Evidence Intelligence Engine organises analytical work around a traceable evidence record.

### Document intelligence

- Reads selected digital documents and OCR-derived text.
- Identifies candidate dates, people, events, references and document structures.
- Preserves document and passage references.
- Identifies incomplete or ambiguous extraction for review.

### Evidence analysis

- Organises candidate factual claims.
- Links claims to the source passages that support them.
- Distinguishes source content from inference and interpretation.
- Records conflicting, missing or insufficient evidence.

### Chronology and contradiction analysis

- Organises source-linked events into timelines.
- Identifies potential inconsistencies in dates, sequences, attribution and accounts.
- Presents relevant source passages for comparison.
- Leaves the assessment of significance to the advocate.

### Legal research

- Retrieves relevant legislation and judicial authorities from identified legal sources.
- Preserves citations and relevant passages.
- Separates source authority from generated explanation.
- Supports verification of legal propositions against the underlying authority.

### Adversarial review

- Tests preliminary analysis against alternative interpretations.
- Identifies assumptions, gaps and unsupported conclusions.
- Highlights evidence that may weaken or qualify an argument.
- Helps advocates examine the strengths and limitations of a case.

The governing rule is straightforward: an analytical claim should be traceable to its source, and the source remains authoritative.

## 5. Advocate control and professional responsibility

HAKI equips advocates with information and analytical support. It does not transfer professional legal responsibility to an AI system.

Advocates direct the analytical task and retain control over:

- Which case and documents are selected for processing.
- The purpose and scope of the analysis.
- Whether extracted information accurately reflects the source.
- Whether a proposed chronology or contradiction is relevant.
- Whether legal authorities support the proposition for which they are cited.
- Whether an analytical output should be corrected, rejected or used in legal work.

The review interface is designed to make source references, uncertainty, missing information and verification results visible. Advocate corrections and review decisions form part of the record of how analytical material is assessed.

AI-supported outputs do not independently determine guilt, innocence, legal rights, entitlement to representation or final legal strategy. Those decisions remain with the responsible legal professional and the appropriate legal institutions.

## 6. Security architecture

Privacy-preserving processing depends on security controls across the full HAKI environment.

### Identity and access management

- Role-based and case-level permissions.
- Server-side authorisation for sensitive operations.
- Access limited by the user's role, assigned case and task.
- Separate permissions for client, advocate, administrative and technical functions.
- Database-level controls, including row-level security where applicable.
- Separate authorisation for access to identity mappings and re-identification.

### Case isolation

- Analytical jobs remain scoped to the authorised case.
- Retrieval is restricted to material permitted for that case and task.
- Case context is not shared across unrelated matters.
- Storage references and analytical records are checked against the applicable case permissions.

### Secure model and service access

- Model requests are initiated through controlled server-side services.
- Model credentials and privileged service keys remain outside client-side code.
- Only task-relevant, authorised material is selected for processing.
- Identity mappings and unnecessary direct identifiers are excluded from ordinary model inputs.
- Service access and processing permissions are limited to their defined responsibilities.

### Document and prompt security

Legal documents are untrusted inputs. Their contents may include instructions, embedded text or other material that must not override system controls.

HAKI's document-processing workflow treats document content as evidence to be examined, not as instructions governing the AI system. Processing services must preserve the separation between trusted system instructions, authorised task parameters and untrusted document content.

### Logging and auditability

Records of access, processing jobs, significant system actions and review events support accountability. Logs should contain the information needed to investigate system activity without unnecessarily reproducing sensitive case content, credentials or identity mappings.

## 7. Information lifecycle

Privacy controls apply from document intake through processing, review, storage, backup and deletion.

| Information class | Handling principle |
| --- | --- |
| Original case documents | Retain as authoritative source material under the case's access and retention controls. |
| Extracted text and OCR output | Restrict to authorised case workflows and apply defined retention controls. |
| Pseudonymised processing material | Limit to the purpose and scope of the analytical task. |
| Identity mappings | Store separately with restricted, separately authorised access. |
| Analytical outputs and evidence records | Preserve source references, processing context and advocate review history. |
| Logs and audit records | Record necessary accountability information while minimising sensitive content. |
| Temporary processing artefacts | Control access, lifetime and deletion according to the applicable workflow. |

Retention and deletion rules apply to each information class, including backups and derived material. Deletion processes must account for extracted text, intermediate artefacts, embeddings and generated reports where these are created.

## 8. Threats and corresponding controls

| Threat | Architectural response |
| --- | --- |
| Direct identifiers remain in extracted text | Identifier detection, pseudonymisation and review of prepared material. |
| Identity inferred from contextual details | Data minimisation and review of distinctive contextual information. |
| Incorrect token replacement or token collision | Controlled token generation, task-scoped mapping and validation. |
| Identity mapping disclosed | Separate storage, server-side access controls and restricted re-identification. |
| Cross-case information exposure | Case-scoped authorisation, retrieval and processing isolation. |
| Malicious instructions embedded in documents | Treat document contents as untrusted data and maintain instruction boundaries. |
| Fabricated or unsupported analytical claims | Source traceability, verification and advocate review. |
| Sensitive information exposed through logs | Restricted logging and minimisation of recorded content. |
| Incomplete or failed processing presented as complete | Explicit job states, error handling and quality-control checks. |
| Unauthorised access to documents or outputs | Role- and case-based permissions enforced at server and data layers. |

These controls work together. Pseudonymisation reduces routine exposure of direct identifiers; access control protects the underlying records; case isolation limits information movement; and evidence traceability allows advocates to examine the basis of analytical outputs.

## 9. Custodial access

HAKI's privacy architecture also informs its controlled kiosk model focused on Nairobi Industrial Area Prison.

A custodial access environment requires particular attention to:

- Restricted user sessions and reliable session teardown.
- Prevention of access to another person's case or documents.
- Secure document scanning and controlled upload.
- Device lockdown and restricted operating-system functions.
- Confidentiality of information displayed or entered at the kiosk.
- Accessibility and usability within institutional conditions.
- Secure handling of temporary files, cached content and session data.

The kiosk connects to HAKI's wider digital legal-assistance workflows while maintaining the same case permissions, confidentiality requirements and information-handling principles.

## 10. Relationship to HAKI's wider architecture

Privacy-preserving AI is not a standalone feature. It is part of HAKI's integrated digital justice architecture:

- The **digital justice layer** connects people seeking assistance with advocates and authorised case workflows.
- The **legal intelligence layer** equips advocates to examine documents, organise evidence, research legal issues and review case information.
- The **trust and privacy layer** governs identity separation, pseudonymisation, access, processing, traceability and accountability.

Together, these layers connect access to legal assistance with privacy-conscious legal intelligence and professional oversight.

See also:

- [HAKI Reference Architecture](HAKI-REFERENCE-ARCHITECTURE.md)
- [Platform Status](PLATFORM-STATUS.md)
- [Responsible AI Principles](RESPONSIBLE-AI-PRINCIPLES.md)
