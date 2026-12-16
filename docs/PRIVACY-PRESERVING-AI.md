# Privacy-preserving AI for HAKI legal intelligence

HAKI is developing one GPT-powered Legal Intelligence Engine to support advocates handling document-intensive criminal matters. The privacy architecture is designed around a clear rule: the advocate reviews the original material first, and external AI processing begins only after pseudonymised material has passed validation and received explicit advocate approval.

## 1. Advocate-led privacy workflow

1. HAKI receives a legal-assistance request and stores original documents in private storage, unchanged.
2. An advocate reviews the request and original documents and authorises detailed processing.
3. Document-processing services extract digital text and use OCR to read scanned pages. These services make content searchable and machine-readable; they do not perform legal analysis.
4. A server-side privacy pipeline identifies direct identifiers and contextual details that could reveal identity.
5. The pipeline replaces identifying details with consistent, case-scoped pseudonymous references. The identity mapping is stored separately in a protected server-side vault.
6. HAKI validates identifier coverage, token consistency, contextual disclosure risk and preservation of evidential meaning.
7. The advocate reviews the pseudonymised material, corrects issues and explicitly approves it for external AI processing.
8. Failed validation or missing approval blocks external AI processing.
9. The GPT engine receives only approved pseudonymised text and controlled source references; it never receives the mapping vault or original identifiable files.
10. Independent Verification and Quality Control examine outputs.
11. A separate server-side service reconstructs identities after analysis and checks and before the authorised advocate sees the results.

## 2. External model boundary

External model inputs are limited to the approved pseudonymised content required for the authorised task. The model provider receives no identity mapping and no original identifiable documents or image files. Source references are controlled references used to ground the analysis; they do not grant the external model unrestricted access to original storage.

Pseudonymisation does not guarantee anonymity. Contextual details and combinations of facts can create re-identification risk. HAKI assesses direct and contextual identifiers and blocks processing when required safeguards are not satisfied.

## 3. One GPT engine and five analytical functions

The same underlying GPT model performs five specialised functions through coordinated tasks:
1. Document Intelligence.
2. Evidence Analysis.
3. Chronology and Contradiction Analysis.
4. Kenyan Legal Research.
5. Adversarial Review.

The AI Intelligence Orchestrator coordinates task dependencies and structured outputs. Independent Verification checks source references, quotations, dates and citation metadata where possible. Quality Control identifies incomplete work and unresolved failures. These safeguards are separate from model analysis and do not replace advocate review.

## 4. Identity-mapping vault and reconstruction

The identity-to-token mapping remains in a separate protected server-side vault. The GPT engine and external model provider receive no vault credentials, direct access or reconstruction capability.

After AI analysis and verification, a separate permission-controlled server-side service checks the advocate's role, active case assignment and purpose, then resolves only the identities needed for the advocate-facing view. If authorisation or mapping validation fails, identity-resolved presentation fails closed.

## 5. Original evidence and source traceability

Original documents remain unchanged and authoritative. Extracted text, OCR results and AI-generated findings are separate records. Every analytical proposition should retain document, page or passage references and must remain distinguishable from an allegation, inference or verified source quotation. A source-reference check does not prove that an allegation is true.

## 6. Evaluation and deployment gates

Before any real-client external AI processing, YOLARA must validate:
- Identifier detection on representative synthetic documents, including OCR errors, aliases and contextual combinations.
- False-negative and false-positive behaviour.
- Token consistency and cross-case isolation.
- Residual re-identification risk after advocate review.
- Prompt-injection resistance and output leakage.
- Source attribution and citation validity.
- Access controls, auditability and secure identity reconstruction.
- Provider terms, data-processing arrangements, hosting, cross-border transfers, retention, deletion and incident response.
- Failure behaviour and recovery under realistic conditions.

Pseudonymisation is described as privacy protection, not anonymisation. Real-client processing requires the relevant technical, legal, privacy and governance approvals and tests.
