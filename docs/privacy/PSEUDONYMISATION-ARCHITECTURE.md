# HAKI pseudonymisation architecture

## Purpose and position

Pseudonymisation is a mandatory privacy boundary in the proposed Evidence Intelligence workflow. It sits after trusted document extraction and identifier detection, and before case content is sent to analytical agents or external model providers.

It is not a claim of anonymisation. Original identities remain recoverable through separately protected information and contextual details may still identify a person.

## Processing sequence

1. Receive and privately store the original document through an authorised HAKI upload workflow.
2. Extract text and page/passage references inside a trusted processing boundary.
3. Detect direct identifiers and contextual identifiers.
4. Assess task purpose and determine which identifiers should be tokenised, masked, generalised or retained.
5. Generate stable, opaque, case-scoped pseudonyms.
6. Store identity mappings in a separate protected vault.
7. Provide only task-scoped pseudonymised content and necessary source references to agents.
8. Validate outputs for accidental identifier leakage.
9. Permit identity reconstruction only through a separately authorised server-side process.

## Identifier categories

Detection should consider names and aliases, national identity/passport numbers, phone numbers, email addresses, addresses, dates of birth, unique case references, vehicle registrations, institutional references, relatives and associates, and combinations of contextual facts.

## Context preservation

Not every date, location or entity should be masked automatically. Chronology, location and relationships may be material to legal analysis. Apply task-specific rules:
- Preserve where needed and risk is acceptable under approved safeguards.
- Tokenise where stable relationships are needed but identity is not.
- Generalise or mask where precise detail is unnecessary and re-identification risk is material.
- Escalate uncertain cases for authorised review.

The decision and policy version should be recorded without exposing original values in ordinary logs.

## Token requirements

Production tokens must be opaque, non-semantic, collision-resistant and scoped to the relevant case or processing purpose. Human-readable examples such as CLIENT_001 are illustrative labels only and must not be treated as secure token-generation guidance.

The same entity should resolve consistently within the permitted scope. Cross-case token reuse should not enable linkage between unrelated matters.

## Failure handling

If identifier detection or pseudonymisation fails, the system must not send raw case content to an external model as a fallback. It should stop the affected task, retain a safe failure status and route the issue for authorised resolution.

## Security boundary

The pseudonymisation service and token vault must be server-side. Agents and model providers must not have vault credentials, direct vault access or reconstruction tools. The original source remains in private storage and is accessed under existing case permissions.

## Validation

Test with synthetic documents containing names, aliases, ID numbers, phone numbers, addresses, dates, locations, OCR errors and contextual combinations. Evaluate missed identifiers, false positives, token consistency, cross-case isolation, output leakage and recovery behaviour before real case processing.
