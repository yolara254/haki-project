# HAKI pseudonymisation architecture

## Purpose and position

Pseudonymisation protects personal and sensitive information before authorised content is processed by the GPT-powered Legal Intelligence Engine. It is applied to extracted text; it does not change original documents. Pseudonymisation is not anonymisation and does not eliminate contextual re-identification risk.

## Advocate-led processing

1. HAKI stores the original document unchanged.
2. An advocate reviews the request and original material and authorises detailed processing.
3. Trusted document-processing services extract digital text and OCR scanned pages.
4. Identifier detection assesses direct identifiers and contextual details that could reveal identity.
5. A server-side service applies consistent case-scoped pseudonymous references to extracted text.
6. The token-to-identity mapping is stored separately in the protected server-side vault.
7. Privacy validation checks identifier coverage, token consistency, contextual disclosure risk and preservation of evidential meaning.
8. The advocate reviews the prepared content, corrects issues and explicitly approves it before external GPT processing.
9. If validation or approval is incomplete, external processing remains blocked.
10. Only approved pseudonymised text and controlled source references are passed to GPT tasks.

## Identifier categories

Detection considers names and aliases, national identity/passport numbers, phone numbers, email addresses, addresses, dates of birth, unique case references, vehicle registrations, institutional references, relatives and associates, and combinations of contextual facts.

## Context preservation

Dates, locations and relationships carry evidential meaning. HAKI applies task-specific treatment:
- Preserve details when necessary for the task and residual risk is within the approved threshold.
- Tokenise entities when stable relationships are required without exposing identity.
- Generalise or mask details when precision is unnecessary and re-identification risk is material.
- Route uncertain detections for authorised review.

The selected treatment and policy version are recorded without exposing original values in ordinary logs.

## Token requirements

Production tokens are opaque, non-semantic, collision-resistant and scoped to the case and approved processing purpose. Human-readable examples such as CLIENT_001 are illustrative labels, not secure token-generation guidance.

The same entity resolves consistently within the permitted scope. Cross-case token reuse does not enable linkage between unrelated matters.

## Failure handling

If identifier detection, pseudonymisation or privacy validation fails, external model processing stops. HAKI retains a safe failure status and routes the issue for authorised resolution. No raw case content is sent to an external model as a fallback.

## Security boundary

The pseudonymisation service and token vault operate server-side. The GPT engine and model provider have no vault credentials, direct vault access or reconstruction tools. The original source remains in private storage and is accessed under existing case permissions.

## Validation

Synthetic documents include names, aliases, ID numbers, phone numbers, addresses, dates, locations, OCR errors and contextual combinations. Evaluation covers missed identifiers, false positives, token consistency, cross-case isolation, output leakage and recovery behaviour before real case processing.
