# HAKI threat model

This threat model identifies the information and services HAKI must protect, the threats that could affect them, and the safeguards used or being developed to reduce those risks.

## Assets and people to protect

- **Client and case information:** Personal details, legal-assistance requests, case records and communications.
- **Case documents:** Files uploaded or scanned for legal review.
- **Identity links:** Information that connects pseudonymous reference codes to individual clients.
- **AI processing workflows:** Document text, model inputs, generated outputs and intermediate processing data.
- **User accounts and administrative functions:** Client, advocate and administrator access, permissions and actions.
- **Service availability and integrity:** Reliable access to HAKI and accurate handling of case information.

Clients, advocates, administrators and YOLARA may be affected by security failures. Threats may arise from malicious actors, compromised accounts, misuse of legitimate access, hostile documents, software errors or accidental disclosure.

## Threats and safeguards

| Asset or workflow | Threat | Potential impact | Safeguards and control status |
|---|---|---|---|
| Case records and accounts | Unauthorised access or compromised credentials | Exposure or alteration of confidential case information | Authentication, role-based permissions and database row-level security are part of the platform's access-control model. Access restrictions and auditability remain important safeguards. |
| Uploaded and scanned documents | Malformed files, malware or hostile content | Unsafe file handling, service disruption or manipulation of downstream processing | Private document storage and controlled upload workflows support protection of case files. File validation and safe processing must be maintained and tested. |
| Identity links | Disclosure of the mapping between reference codes and clients | Re-identification and exposure of sensitive legal information | Keep identity mappings separate from pseudonymised material and restrict access to authorised personnel. |
| AI model inputs | Direct identifiers or unnecessary sensitive details included in prompts | Disclosure of client information to an AI service | Data minimisation, identifier detection and pseudonymisation are part of the AI privacy design. AI-assisted processing remains under development and is not enabled for live case processing. |
| AI model outputs | Hallucinated facts, inaccurate extraction or misleading summaries | Incorrect information influencing legal work | Outputs must be checked against source documents and reviewed by an advocate before use. These controls must be evaluated as AI capabilities are developed. |
| Document content | Prompt injection or malicious instructions embedded in files | Manipulated model behaviour or unreliable output | Treat document content as untrusted input. Processing controls must prevent document instructions from overriding system rules or authorisations. |
| Logs and temporary processing data | Sensitive information retained or exposed | Secondary disclosure of client information | Minimise sensitive logging, restrict access and define retention and deletion controls for each processing workflow. |
| Advocate and administrator functions | Excessive privileges, account misuse or unauthorised changes | Improper access, disclosure or alteration of case information | Apply role separation, least-privilege access, authorisation checks and reviewable records of significant actions. |
| Shared or sequential kiosk use | A session remains active or exposes a previous user's information | One person may access another person's account or case information | Restricted sessions, inactivity handling, sign-out and secure session teardown are central to the kiosk design and must be tested in the custodial environment. |
| Service and network | Outage, interruption or loss of connectivity | Users may be unable to submit requests or access case information | Assess network reliability, recovery procedures, backups and operational support as part of service continuity planning. |

## Current platform and AI development

HAKI's digital platform uses authenticated access, database-level access controls and private document storage to protect case information.

AI-assisted document reading, OCR, information extraction, pseudonymisation and case analysis are under development. AI processing is not enabled for live case processing. The safeguards described for those workflows are design and development controls that require testing before operational use.

## Ongoing security priorities

Security work should continue to focus on:

- Testing access controls and case-level isolation.
- Verifying that users cannot access another person's records or documents.
- Validating uploaded and scanned files before processing.
- Testing identifier detection and pseudonymisation against realistic document variations.
- Protecting identity mappings and limiting access to them.
- Testing resistance to prompt injection and other hostile document content.
- Checking AI-generated information against source documents and requiring advocate review.
- Reviewing logs, temporary files, retention and deletion behaviour.
- Testing kiosk session isolation and secure teardown before any custodial use.
- Maintaining incident response, recovery and service continuity procedures.
