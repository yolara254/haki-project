# HAKI secure identity reconstruction

## Purpose

Pseudonymised analysis sometimes needs to be interpreted alongside an original document. Reconstruction is the controlled process through which an authorised advocate can resolve a pseudonymous reference or open the corresponding original source. It is not a feature available to analytical agents.

## Required sequence

1. An authenticated advocate requests to view a specific finding or source.
2. The server verifies the advocate's current case assignment, role, permissions and purpose of access.
3. The service identifies the minimum token or source reference needed.
4. If token resolution is necessary, a server-side reconstruction service requests the relevant mapping from the protected vault.
5. The original document is retrieved through the existing private-storage access path.
6. The advocate receives the permitted source view.
7. The service records a reconstruction/access event without copying identity values into logs.
8. The pseudonymised analytical record remains unchanged.

## Controls

- No direct vault access from the browser.
- No vault access for any AI agent or external model provider.
- No bulk resolution by default.
- Case-level authorisation on every request.
- Short-lived access where signed source links are used.
- Audit events for successful and denied requests.
- No identity values in telemetry or error messages.
- Revoke access when case assignment or authorisation changes.
- Separate governance for exceptional administrative access.

## Advocate experience

The interface should show the pseudonymised finding with its source document and page/passage reference. An authorised advocate can open the original source through the normal case permission pathway. Where identity resolution is needed, the interface should request only the specific authorised resolution rather than exposing a complete mapping table.

## Safety and status

Reconstruction does not change the source document or certify an AI conclusion. It provides controlled access to the original context for professional review. The implementation must be tested using synthetic identities and must not be described as operational until access checks, audit records and cross-case isolation have been validated.
