# Privacy-preserving AI for legal-document intelligence

HAKI's AI development is focused on supporting legal professionals with document-intensive workflows while protecting the confidentiality of legal information.

Legal documents may contain names, identity numbers, addresses, contact details, case references and sensitive narratives. HAKI's privacy-conscious design direction considers how document reading, OCR, information extraction and case analysis can be supported while limiting unnecessary exposure of personal information.

## Intended AI-assisted capabilities

- **Document reading and OCR:** transform scanned and digital legal documents into text that can be searched and reviewed.
- **Information extraction:** identify and organise relevant details such as dates, names, references and events.
- **Pseudonymisation:** replace or mask direct identifiers in appropriately authorised processing workflows.
- **Case analysis:** organise and examine case information to support advocate review.
- **Human verification:** keep qualified legal professionals responsible for validating information and deciding how it is used.

## Privacy and security design considerations

1. Define a specific processing purpose.
2. Minimise information to what the task requires.
3. Detect direct and contextual identifiers.
4. Apply task-scoped pseudonymisation where appropriate.
5. Keep identity mappings separately protected.
6. Authorise each operation by user, case and purpose.
7. Exclude identity mappings, credentials and unnecessary source material from model inputs.
8. Validate structured outputs and their support in source documents.
9. Require advocate review before legal use.
10. Approve retention, deletion, backups and incident handling for each processing workflow.

Pseudonymisation is not anonymisation. Context may still identify a person, and any re-identification mapping requires strict protection and access limitation.

## Risks to manage

Relevant risks include missed identifiers in OCR, token collisions, contextual re-identification, prompt injection in documents, inaccurate extraction, hallucinated legal facts, sensitive logging, mapping disclosure and cross-case contamination.

## Human oversight

AI-supported information is intended to assist legal professionals. It must not independently determine legal rights, guilt, innocence, entitlement to representation or final legal strategy. Advocates remain responsible for reviewing outputs against source documents and applying professional judgement.

## Custodial context

The same privacy principles are relevant to HAKI's kiosk feasibility work at Nairobi Industrial Area Prison. A custodial environment requires additional attention to restricted sessions, confidentiality, physical observation, device controls, scanning workflows, institutional procedures and secure session teardown.

This document describes design direction and safeguards to guide development. Specific processing workflows require appropriate technical, legal, privacy and institutional assessment.
