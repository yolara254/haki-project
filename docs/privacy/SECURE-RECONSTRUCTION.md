# HAKI secure identity reconstruction

## Purpose

Identity reconstruction resolves internal case-scoped pseudonyms to the real identities required for an authorised advocate to understand and use case findings. Pseudonyms are an internal privacy control for GPT processing; they are not the identity format of the advocate workspace.

Reconstruction is performed by a separate server-side service. It is not an AI task or model capability and is unavailable to the GPT engine and external model provider.

## Advocate-led reconstruction sequence

1. An advocate reviews the request and original documents and authorises detailed processing.
2. HAKI extracts text and uses OCR for scanned pages, retaining controlled source references.
3. A server-side privacy pipeline detects identifiers and contextual risks, pseudonymises the extracted text and validates the result.
4. The advocate reviews, corrects and explicitly approves the pseudonymised material.
5. The GPT engine performs five coordinated analytical functions using only approved pseudonymised content and controlled source references.
6. Independent Verification and Quality Control check outputs.
7. The server verifies current advocate assignment, role, case permissions and purpose.
8. The reconstruction service resolves only the tokens required for advocate review.
9. HAKI presents identity-resolved findings in the Evidence Ledger and advocate workspace.
10. The reconstruction event is recorded without copying identity values into logs.

## Controls

- No direct vault access from the browser.
- No vault access for the GPT engine or external model provider.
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

The advocate-facing Evidence Ledger and analysis reports display actual names and identities, subject to case permissions. The interface preserves source-document and page/passage references and distinguishes evidence, allegation, inference, uncertainty and verification status.

The advocate does not decode pseudonyms or work from pseudonym-only findings. Original documents remain available through the existing private-storage access path.

## Safety and status

Reconstruction does not change source documents or certify an AI conclusion. It resolves identities for professional review. Synthetic identities are used to test mapping accuracy, permissions, audit records, failure behaviour and cross-case isolation. Implementation status is recorded in [Platform Status](../PLATFORM-STATUS.md).
