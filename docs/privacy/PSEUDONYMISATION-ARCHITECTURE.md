# HAKI pseudonymisation architecture

## Purpose and position

Pseudonymisation protects identities during AI processing in both stages of HAKI's intelligence workflow. It follows trusted document extraction, identifier detection and contextual re-identification assessment. It precedes external analytical processing.

Pseudonymisation is not anonymisation. Original identities remain recoverable only through the separately protected mapping vault and controlled server-side reconstruction service. Contextual details remain part of the re-identification risk assessment.

## Two-stage processing

### Stage 1 — Preliminary Case Assessment

1. Receive and privately store the original document through an authorised HAKI upload workflow.
2. Extract text and page/passage references inside the trusted processing boundary.
3. Detect direct and contextual identifiers.
4. Assess task purpose and determine which details require tokenisation, masking, generalisation or protected retention.
5. Generate stable, opaque, case-scoped pseudonyms.
6. Store identity mappings in the separate protected vault.
7. Validate identifier coverage, token consistency, contextual disclosure risk and preservation of evidential meaning.
8. Release only minimum-necessary approved pseudonymised content to the Case Intake and Assessment Agent.
9. Run source and output checks.
10. Reconstruct identities server-side before the preliminary brief reaches the authorised advocate.

### Stage 2 — Full Case Processing

1. The advocate accepts representation and initiates the dedicated **Full Case Processing** control.
2. HAKI prepares case-scoped pseudonymisation across relevant documents.
3. The system checks direct identifiers, contextual re-identification risk, token consistency and evidential meaning.
4. HAKI presents the proposed pseudonymisation for advocate review.
5. The advocate approves or corrects the preparation.
6. External analytical processing begins only after the required approval.
7. The five specialised agents receive approved task-scoped pseudonymised content.
8. Agent outputs retain internal tokens through analysis, verification and quality control.
9. The reconstruction service resolves identities before findings reach the advocate-facing Evidence Ledger and workspace.

## Identifier categories

Detection covers names and aliases, national identity/passport numbers, phone numbers, email addresses, addresses, dates of birth, unique case references, vehicle registrations, institutional references, relatives and associates, and combinations of contextual facts.

## Context preservation

Dates, locations and relationships carry evidential meaning. HAKI applies task-specific treatment:
- Preserve details when they are necessary for the task and residual risk is within the approved threshold.
- Tokenise entities when stable relationships are required without exposing identity.
- Generalise or mask details when precision is unnecessary and re-identification risk is material.
- Route uncertain detections for authorised review.

The selected treatment and policy version are recorded without exposing original values in ordinary logs.

## Token requirements

Production tokens are opaque, non-semantic, collision-resistant and scoped to the relevant case or processing purpose. Human-readable examples such as CLIENT_001 are illustrative labels, not secure token-generation guidance.

The same entity resolves consistently within the permitted scope. Cross-case token reuse does not enable linkage between unrelated matters.

## Failure handling

If identifier detection, pseudonymisation or privacy validation fails, external model processing stops. HAKI retains a safe failure status and routes the issue for authorised resolution. No raw case content is sent to an external model as a fallback.

## Security boundary

The pseudonymisation service and token vault operate server-side. Agents and model providers have no vault credentials, direct vault access or reconstruction tools. The original source remains in private storage and is accessed under existing case permissions.

## Validation

Synthetic documents include names, aliases, ID numbers, phone numbers, addresses, dates, locations, OCR errors and contextual combinations. Evaluation covers missed identifiers, false positives, token consistency, cross-case isolation, output leakage and recovery behaviour before real case processing.
