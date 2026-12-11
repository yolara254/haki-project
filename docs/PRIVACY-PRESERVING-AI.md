# Privacy-preserving AI for legal-document intelligence

HAKI's AI development focuses on supporting legal professionals with document-intensive workflows while protecting the confidentiality of legal information.

Legal documents may contain names, identity numbers, addresses, contact details, case references and sensitive narratives. HAKI's privacy-conscious approach considers how document reading, OCR, information extraction and case analysis can be supported while limiting unnecessary exposure of personal information.

## AI-assisted capabilities under development

- **Document reading and OCR:** converting scanned and digital legal documents into text that can be searched and reviewed.
- **Information extraction:** identifying and organising relevant details such as dates, names, references and events.
- **Pseudonymisation:** replacing or masking direct identifiers in appropriately authorised processing workflows.
- **Case analysis:** organising and examining case information to support advocate review.
- **Human verification:** keeping qualified legal professionals responsible for validating information and deciding how it is used.

## Privacy and security design

HAKI's privacy-preserving approach is built around the following safeguards:

1. **Purpose limitation:** define the specific purpose for each processing activity.
2. **Data minimisation:** use only the information required for the task.
3. **Identifier detection:** identify direct identifiers and consider contextual details that may reveal identity.
4. **Task-scoped pseudonymisation:** replace or mask identifiers where appropriate for the authorised task.
5. **Separate identity mapping:** protect any identifier-to-token mapping separately from the pseudonymised material.
6. **Controlled authorisation:** limit each operation by user, case and purpose.
7. **Restricted model inputs:** exclude identity mappings, credentials and unnecessary source material from model inputs.
8. **Output validation:** check structured outputs against the source documents.
9. **Professional review:** require advocate review before information is used in legal work.
10. **Lifecycle controls:** define retention, deletion, backup and incident-handling requirements for each processing workflow.

Pseudonymisation replaces direct personal identifiers with reference codes, but other details in a case may still reveal a person's identity. Any information linking those codes to actual clients must remain securely protected and accessible only to authorised personnel.

## Risks to manage

The design must account for risks including:

- Identifiers missed during OCR or information extraction.
- Token collisions or incorrect replacement of identifiers.
- Re-identification through contextual details.
- Prompt injection or malicious instructions embedded in documents.
- Inaccurate extraction or fabricated legal facts.
- Sensitive information appearing in logs.
- Disclosure of identity mappings.
- Information from one case appearing in another case's workflow.

## Human oversight

AI-supported information is intended to assist legal professionals. It must not independently determine legal rights, guilt, innocence, entitlement to representation or final legal strategy.

Advocates remain responsible for reviewing outputs against source documents, applying professional judgement and deciding what information may be used in a matter.

## Custodial context

The same privacy principles apply to HAKI's kiosk feasibility work at **Nairobi Industrial Area Prison**. A custodial environment requires additional attention to restricted sessions, confidentiality, physical observation, device controls, scanning workflows, institutional procedures and secure session teardown.
