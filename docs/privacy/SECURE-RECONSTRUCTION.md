# HAKI secure identity reconstruction

## Purpose

Identity reconstruction resolves internal case-scoped pseudonyms to the real identities required for an authorised advocate to understand and use case findings. Pseudonyms are an internal privacy control for AI processing; they are not the identity format of the advocate workspace.

Reconstruction is performed by a separate server-side service. It is not an agent capability and is unavailable to external model providers.

## Two-stage reconstruction sequence

### Stage 1 — Preliminary Case Assessment

1. An authorised intake upload passes trusted extraction and privacy validation.
2. The Case Intake and Assessment Agent prepares an evidence-linked preliminary brief using pseudonymised content.
3. Source and output checks verify the brief's references and structure.
4. The server verifies the advocate's role, assignment, case permissions and purpose.
5. The reconstruction service resolves only the tokens needed for the brief using the protected mapping vault.
6. HAKI presents the preliminary brief with actual names and identities to the authorised advocate.
7. The reconstruction event is recorded without copying identity values into logs.

### Stage 2 — Full Case Processing

1. The advocate accepts representation and initiates the dedicated **Full Case Processing** control.
2. The advocate reviews and approves or corrects the proposed pseudonymisation.
3. The five specialised agents analyse approved pseudonymised content.
4. Verification and quality control complete.
5. The server verifies current advocate assignment, role, case permissions and purpose.
6. The reconstruction service resolves only the tokens required for the findings.
7. HAKI presents identity-resolved findings in the Evidence Ledger and advocate workspace.
8. The reconstruction event is recorded.

## Controls

- No direct vault access from the browser.
- No vault access for any AI agent or external model provider.
- No unrestricted bulk resolution.
- Case-level authorisation on every request.
- Purpose-bound reconstruction and minimum-token resolution.
- Short-lived access where signed source links are used.
- Audit events for successful and denied requests.
- No identity values in telemetry or error messages.
- Access revocation when case assignment or authorisation changes.
- Separate governance for exceptional administrative access.
- Unresolved tokens are flagged for review and are never presented as identified persons.

## Advocate experience

The advocate-facing brief, Evidence Ledger and analysis reports display actual names and identities, subject to case permissions. The interface preserves source-document and page/passage references and distinguishes evidence, allegation, inference, uncertainty and verification status.

The advocate does not decode pseudonyms or work from pseudonym-only findings. Original documents remain available through the existing private-storage access path.

## Safety and status

Reconstruction does not change source documents or certify an AI conclusion. It resolves identities for professional review. Synthetic identities are used to test mapping accuracy, permissions, audit records, failure behaviour and cross-case isolation. Implementation status is recorded in [Platform Status](../PLATFORM-STATUS.md).
