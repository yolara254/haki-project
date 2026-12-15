# Privacy-preserving AI for legal-document intelligence

HAKI's privacy architecture protects sensitive information across preliminary case assessment and full case intelligence. Legal documents contain names, identity numbers, addresses, contact details, case references, family relationships and sensitive narratives. HAKI separates identifiable source records from the content used for authorised AI analysis while ensuring that advocates receive usable, identity-resolved information.

The architecture uses trusted extraction, identifier detection, contextual re-identification assessment, task-scoped pseudonymisation, a separately protected token-mapping vault, privacy validation and controlled identity reconstruction.

## 1. Privacy across the two-stage lifecycle

Both stages use the same trusted intake and privacy boundary. Their triggers and analytical scope differ.

### Stage 1 — Preliminary Case Assessment

1. An authorised HAKI workflow receives and securely stores the original document.
2. A trusted service extracts text and page-level references; OCR handles scanned documents through approved services.
3. Identifier detection identifies direct identifiers and contextual details that increase re-identification risk.
4. A pseudonymisation service prepares task-scoped content.
5. Privacy validation checks identifier coverage, token consistency, contextual disclosure risk and preservation of evidential meaning.
6. The Case Intake and Assessment Agent receives only minimum-necessary approved pseudonymised content.
7. Source checks run on the preliminary brief.
8. A separate server-side reconstruction service resolves identities before the brief reaches the authorised advocate.

### Stage 2 — Full Case Processing

1. The advocate accepts representation and initiates the dedicated **Full Case Processing** control.
2. HAKI prepares case-scoped pseudonymisation across the relevant documents.
3. Privacy validation checks direct and contextual identifiers, consistency and evidential meaning.
4. The advocate reviews and approves or corrects the pseudonymisation.
5. The five specialised agents receive approved task-scoped pseudonymised content.
6. Verification and quality control run on the analytical outputs.
7. A separate server-side reconstruction service resolves identities before findings reach the advocate-facing Evidence Ledger and workspace.

**Pseudonyms are an internal protection for AI processing. Advocates receive real names and identities.**

## 2. External model boundary

Original documents, raw identifiable text and identity mappings remain within the trusted HAKI environment. External AI providers receive only task-specific, privacy-validated pseudonymised content under approved provider, security and data-protection safeguards.

Pseudonymisation does not guarantee anonymity. Contextual details and combinations of facts remain capable of identifying a person. Privacy validation assesses residual risk and limits the content released to each task. If required controls fail or uncertainty exceeds the approved threshold, external processing stops and the material enters an authorised review state.

Local or private model processing remains an option for tasks whose risk profile does not support external processing. The same access controls, auditability and human oversight apply.

## 3. Pseudonymisation principles

- **Case-scoped consistency:** the same person or entity receives a consistent token within the relevant case and authorised processing scope.
- **Purpose limitation:** tokenisation and masking match the specific analytical task.
- **Context preservation:** dates, locations, relationships and sequence information remain available in an appropriately protected form where material to evidence analysis.
- **Original preservation:** original documents remain unchanged and authoritative.
- **Separate mapping:** identity mappings remain separate from pseudonymised text and agent outputs.
- **Least privilege:** only explicitly authorised services and users access mappings or request reconstruction.
- **Traceability:** extracted passages and tokenised content retain stable references to the original document and page or passage.
- **Honest uncertainty:** OCR and identifier detection errors remain visible and trigger review.
- **No anonymity claim:** pseudonymisation reduces direct identification but does not eliminate re-identification risk.

## 4. Identifier and contextual risk detection

Detection covers names and aliases, national identity and passport numbers, phone numbers, email addresses, physical and postal addresses, dates of birth, case/file/occurrence-book references, vehicle registrations, institutional references, relatives or associates, and combinations of contextual facts.

The system distinguishes direct identifiers from contextual identifiers. A date or location is often central to a legal chronology; indiscriminate masking destroys evidential meaning. Task-specific treatment includes preservation, generalisation, masking or tokenisation, with the choice recorded.

## 5. Token design and mapping vault

Tokens are opaque, non-semantic and scoped to a case or processing context. Human-readable labels such as CLIENT_001 and WITNESS_001 are illustrative; production token generation uses unpredictable identifiers.

The mapping record is protected independently from pseudonymised case text. It includes the token, protected original value or secure reference, entity type, case scope, creation metadata and authorised reconstruction policy. It is not stored in an agent-accessible table or returned by general case-analysis queries.

## 6. Privacy validation and release gate

The Privacy Validation Engine checks:
- Direct identifier detection coverage.
- Contextual re-identification risk.
- Consistent token use across relevant documents.
- Correct mapping and token integrity.
- Preservation of relationships and evidential meaning.
- Task-level data minimisation.
- Exclusion of the mapping vault and unnecessary source material.

For Stage 1, successful validation releases only the minimum content required for preliminary assessment. For Stage 2, the advocate reviews and approves the prepared pseudonymisation before analytical agents receive the content.

A failed check blocks external model processing. HAKI does not fall back to unpseudonymised inputs.

## 7. Controlled identity reconstruction

Identity reconstruction is a separate server-side service, not an agent capability.

The service confirms advocate assignment, case-level permissions and purpose; resolves only the tokens required; retrieves the relevant mapping from the protected vault; records the reconstruction event; and returns real names and identities only to the authorised HAKI workflow.

Stage 1 reconstruction occurs after preliminary source checks and before the case brief reaches the advocate. Stage 2 reconstruction occurs after agent analysis, verification and quality control and before findings reach the advocate-facing Evidence Ledger and workspace.

Agents and external model providers never access the mapping vault or perform identity reconstruction. An unresolved token is flagged for review and is not silently presented as an identified person.

## 8. Security controls

Controls include server-side authorisation, case-level checks, RLS or equivalent data-layer enforcement, private storage, separate mapping permissions, encryption in transit and at rest, managed key access, no privileged keys in frontend code, no sensitive content in logs, prompt-injection protections, cross-case isolation tests, retention/deletion rules and incident response.

## 9. Risks and failure handling

The design addresses OCR errors, missed or incorrectly detected identifiers, token collisions, inconsistent pseudonyms, contextual re-identification, prompt injection, sensitive output leakage, mapping disclosure, cross-case leakage and partial processing.

If a required privacy control fails, downstream external AI processing stops. Partial outputs remain labelled and do not appear complete.

## 10. Custodial context

The same privacy requirements apply when documents enter through an authorised custodial kiosk. Additional controls cover shared-device session isolation, physical observation, document scanning, restricted local storage, secure teardown and institutionally agreed procedures.

## 11. Status and validation

The two-stage privacy architecture is defined. Implementation and validation status is recorded in [Platform Status](PLATFORM-STATUS.md). Before real client documents enter external model processing, YOLARA validates identifier-detection performance, residual re-identification risk, access controls, provider safeguards, retention/deletion behaviour and both stages of the synthetic-data workflow.
