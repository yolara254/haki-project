# HAKI public threat model

This is a high-level risk register, not a penetration-test report.

| Asset | Threat | Potential impact | Control direction |
|---|---|---|---|
| Case records | Unauthorised access | Confidentiality breach | Least privilege, access checks, audit |
| Uploaded documents | Malformed or hostile files | Unsafe processing | Validation and isolation |
| Identity mapping | Mapping disclosure | Re-identification | Separate storage and narrow permissions |
| Model input | Identifier leakage | Confidentiality breach | Minimisation and leakage tests |
| Model output | Hallucinated facts | Misleading legal work | Source checks and advocate review |
| Document content | Prompt injection | Manipulated output | Treat document text as untrusted |
| Logs | Sensitive retention | Secondary disclosure | Redaction and retention controls |
| Admin functions | Privilege misuse | Improper disclosure | Role separation and audit |

Assume OCR errors, hostile document content, model mistakes and contextual re-identification are possible. Do not publish production secrets, endpoint paths or sensitive configurations.
