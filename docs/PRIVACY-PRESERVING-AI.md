# Privacy-preserving AI for legal-document intelligence

HAKI's legal-intelligence design treats privacy as an architectural boundary that applies before, during and after AI processing. Legal documents may contain names, identity numbers, addresses, contact details, case references, family relationships and sensitive narratives. The objective is to make useful analysis possible while limiting unnecessary exposure of identifiable information.

The intended design uses **trusted extraction, identifier detection, task-scoped pseudonymisation, a separately protected token mapping vault and authorised reconstruction**. These are design requirements; this document does not claim that every control is already implemented or independently validated.

## 1. Privacy boundary in the document lifecycle

1. An authorised HAKI workflow receives and securely stores the original document.
2. A trusted processing service extracts text and page-level references; OCR is used for scanned documents where an approved service is configured.
3. Identifier detection identifies direct identifiers and contextual details that may contribute to re-identification.
4. A pseudonymisation service replaces or masks identifiers according to the task and risk.
5. A separate protected vault stores the mapping between original identifiers and case-scoped tokens.
6. Analytical agents receive only minimum-necessary pseudonymised content and source references.
7. Agent outputs are checked and stored as draft findings.
8. An authorised advocate reviews findings and, where necessary, accesses the original source through existing case permissions or a controlled reconstruction service.

The mapping vault is not an agent tool and must not be included in model context, prompts, logs or ordinary analysis payloads.

## 2. Pseudonymisation principles

- **Case-scoped consistency:** the same person or entity should receive a consistent token within the relevant case and authorised processing scope.
- **Purpose limitation:** tokenisation and masking must be appropriate to the specific analytical task.
- **Context preservation:** dates, locations, relationships and sequence information should not be indiscriminately removed where they are material to evidence analysis.
- **Original preservation:** original documents remain unchanged and authoritative.
- **Separate mapping:** identity mappings are stored separately from pseudonymised text and agent outputs.
- **Least privilege:** only explicitly authorised services and users may access mappings or request reconstruction.
- **Traceability:** extracted passages and tokenised content retain stable references to the original document and page or passage.
- **Honest uncertainty:** OCR and identifier detection can fail; uncertain detections must be flagged and not silently treated as complete.
- **No anonymity claim:** pseudonymisation reduces direct identification but does not eliminate re-identification risk.

## 3. Identifier detection

Detection should consider names and aliases, national identity/passport numbers, phone numbers, email addresses, physical and postal addresses, dates of birth, case/file/occurrence-book references, vehicle registrations, institutional references, relatives or associates, and combinations of contextual facts.

The system should distinguish direct identifiers from contextual identifiers. A date or location may be central to a legal chronology; masking it by default could destroy evidential meaning. Task-specific treatment may include preservation, generalisation, masking or tokenisation, with the choice recorded.

## 4. Token design and mapping

Tokens should be opaque, non-semantic and scoped to a case or processing context. Human-readable labels such as CLIENT_001 and WITNESS_001 are illustrative only; production token generation must avoid predictable identifiers.

The mapping record should be protected independently from pseudonymised case text. It should include the token, protected original value or secure reference, entity type, case scope, creation metadata and authorised reconstruction policy. It must not be stored in an agent-accessible table or returned by general case-analysis queries.

## 5. Model and service boundary

Before content is sent to an AI provider, apply task-specific data minimisation, remove or pseudonymise identifiers as required, assess residual contextual re-identification risk, exclude identity mappings and unnecessary source material, and use approved providers with appropriate contractual, security and data-protection safeguards.

If pseudonymisation or required safeguards fail, the system must stop or route the task for authorised review. It must not silently fall back to sending unpseudonymised content.

## 6. Secure reconstruction

An authorised advocate may need to interpret a finding in the context of the original record. Reconstruction must occur only through a separate server-side service that confirms case assignment and purpose, resolves only the tokens required, retrieves the original through existing case-level access controls, records the event and does not expose the mapping to agents or ordinary frontend queries.

Where possible, the interface should show the pseudonymised finding alongside a controlled link to the original source passage rather than creating another copy of identifiable content.

## 7. Security controls

Required controls include server-side authorisation, case-level checks, RLS or equivalent data-layer enforcement, private storage, separate mapping permissions, encryption in transit and at rest, managed key access, no privileged keys in frontend code, no sensitive content in logs, prompt-injection protections, cross-case isolation tests, retention/deletion rules and incident response.

## 8. Risks and failure handling

The design must account for OCR errors, missed or incorrectly detected identifiers, token collisions, inconsistent pseudonyms, contextual re-identification, prompt injection, sensitive output leakage, mapping disclosure, cross-case leakage and partial processing.

If a required privacy control fails, downstream external AI processing must not proceed. Partial outputs must be labelled and must not appear complete.

## 9. Custodial context

The same privacy requirements apply when documents enter through an authorised custodial kiosk. Additional controls are needed for shared-device session isolation, physical observation, document scanning, restricted local storage, secure teardown and institutionally agreed procedures.

## 10. Status and validation

The architecture described here is a design specification. Implementation status must be reported accurately in [Platform Status](PLATFORM-STATUS.md). Before real client documents are used for model processing, YOLARA should validate identifier-detection performance, residual re-identification risk, access controls, provider safeguards, retention/deletion behaviour and the full synthetic-data workflow.
