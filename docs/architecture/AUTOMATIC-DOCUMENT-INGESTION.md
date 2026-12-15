# HAKI document intake and two-stage processing

## Purpose

HAKI separates preliminary assessment of a potential matter from full case intelligence after an advocate accepts representation. Every authorised document upload enters secure intake, extraction and privacy preparation. Upload starts Stage 1; it does not automatically start the five-agent full case analysis.

Original documents remain unchanged in private storage. Processing records preserve source-document, page and passage references.

## Common intake and privacy preparation

1. **Upload accepted:** the existing HAKI upload workflow validates and stores the original document in private storage.
2. **Document registered:** the document record links to the client and intake request or existing case where known.
3. **Trusted event emitted:** a server-side event records document identifier, storage reference, uploader, timestamp and association context. Raw text and identity mappings are excluded from exposed event payloads.
4. **Idempotent intake job created:** duplicate events do not create duplicate document records or processing runs.
5. **Association checked:** unresolved case or request relationships enter a restricted pending-association queue. HAKI does not guess the matter.
6. **File checks:** validate file integrity, permitted type, size, security scan status where available and extraction support.
7. **Trusted extraction:** extract digital text and run OCR for scanned pages through approved services. Preserve page and passage references.
8. **Identifier detection:** identify direct identifiers and contextual re-identification risks inside the trusted processing boundary.
9. **Pseudonymisation:** prepare task-scoped pseudonymised content. Store token-to-identity mappings separately in the protected vault.
10. **Privacy validation:** check detection coverage, token consistency, contextual disclosure risk and preservation of evidential meaning. A failed or uncertain check blocks external AI processing and enters a review state.

Both stages use the same privacy boundary. External AI providers receive only task-specific, approved pseudonymised content under applicable provider, security and data-protection safeguards. Original documents and identity mappings remain inside the trusted HAKI environment.

## Stage 1 — Preliminary Case Assessment

### Trigger

An authorised legal-assistance request with uploaded and associated documents starts preliminary assessment after secure intake and privacy validation.

### Agent

The **Case Intake and Assessment Agent** receives only minimum-necessary, privacy-validated, task-scoped pseudonymised content.

### Assessment outputs

The agent prepares a structured preliminary brief containing:
- Nature of the matter and apparent legal-assistance need.
- Parties and entities, represented internally by case-scoped tokens.
- Allegations, charges, claims or issues stated in the source documents.
- Procedural history and important dates.
- Urgent issues, including custody and upcoming court events.
- Missing documents and information.
- Inconsistencies and questions requiring clarification.
- Source document, page and passage references for every factual statement.
- Extraction limitations, uncertainty and unverified matters.

The agent distinguishes source-recorded facts, allegations, client-reported information, inference and unresolved questions. It does not decide whether representation is accepted or determine guilt, innocence, bail, liberty or legal rights.

### Identity reconstruction and advocate brief

After source-reference and output checks, the separate server-side reconstruction service resolves the case-scoped tokens using the protected mapping vault. It prepares an identity-resolved preliminary brief for the authorised advocate workspace. Advocates see real names and identities, not pseudonyms.

The advocate decides whether to accept representation, request more information, decline or refer the matter. Urgent risks are surfaced immediately and do not wait for the representation decision.

## Representation decision

The representation decision is an explicit advocate action recorded in HAKI. Accepting representation changes the matter's status and enables the full case-processing workflow, subject to applicable permissions and privacy controls.

Declined or referred matters follow YOLARA's approved retention, deletion and referral procedures. The preliminary assessment does not automatically activate the five specialised analytical agents.

## Stage 2 — Full Case Processing

### Trigger and control

After accepting representation, the advocate initiates full analysis using the dedicated **Full Case Processing** control in the advocate workspace.

The control starts a case-scoped privacy preparation and review process. It does not immediately send documents to analytical agents.

### Pseudonymisation review

HAKI:
1. Detects direct and contextual identifiers across the case documents.
2. Generates consistent case-scoped pseudonyms.
3. Checks token consistency across documents and relationships.
4. Assesses contextual re-identification risk.
5. Checks that privacy transformations preserve evidential meaning.
6. Presents the proposed pseudonymisation, warnings and unresolved items to the advocate.

The advocate reviews and approves or corrects the privacy preparation. External analytical processing remains blocked until the required review is approved. Corrections are recorded and affected checks are rerun.

### Five-agent analysis

After approval, the orchestrator schedules the five specialised agents using task-scoped pseudonymised content:
1. Document Intelligence Agent.
2. Evidence Analyst Agent.
3. Chronology and Contradiction Agent.
4. Kenyan Legal Research Agent.
5. Adversarial Review Agent.

The orchestrator manages dependencies, parallel tasks, retries and incremental analysis. Agents never access the identity-mapping vault.

### Verification and quality control

The Verification Engine checks deterministic properties such as quotations against extracted text, page references, dates, arithmetic and legal citation metadata. The Quality Control Engine checks completeness, missing source links, agent failures and unresolved verification results.

Incomplete or failed work remains explicitly marked and is not represented as completed analysis.

### Automatic identity reconstruction

After analysis, verification and quality control, the server-side reconstruction service resolves identity tokens using the protected mapping vault. The Evidence Ledger and advocate workspace receive identity-resolved findings, with actual names and identities, source references, uncertainty and limitations.

Pseudonyms are an internal privacy control for AI processing. Advocates do not work from pseudonym-only reports or manually decode tokens.

## Additional documents after representation

New uploads enter common secure intake and extraction. HAKI associates the document with the correct matter, prepares privacy-validated content and updates the case document record.

The system identifies affected evidence entries, timeline events and analysis dependencies. The advocate sees that new material has arrived and initiates full or targeted reprocessing through the case workspace. Existing privacy approval is checked against the new document and processing purpose; changed or elevated privacy risks trigger renewed review.

Prior findings remain versioned and traceable. HAKI does not silently replace earlier analysis.

## Failure and recovery

Processing states include received, validating, awaiting association, extracting, privacy preparation, privacy review, preliminary assessment, awaiting representation decision, full processing ready, awaiting advocate privacy approval, analysing, verifying, quality control, identity reconstruction, completed, completed with warnings, failed and awaiting review.

Failures retain safe diagnostic metadata without raw case text or identity mappings in logs. Retries are idempotent. If extraction, identifier detection, pseudonymisation or privacy validation fails, external model processing does not proceed.

## Acceptance scenarios

### Stage 1 synthetic test
1. A fictional client submits an intake request with multiple synthetic documents.
2. Originals are stored privately and associated with the intake.
3. Extraction, OCR, identifier detection, pseudonymisation and privacy validation run.
4. The Case Intake and Assessment Agent prepares an evidence-linked brief.
5. Source checks run and identities are reconstructed server-side.
6. The advocate sees real names, source references, uncertainty and missing information.
7. The advocate records accept, request-information, decline or referral.

### Stage 2 synthetic test
1. An advocate accepts the fictional matter.
2. The advocate selects **Full Case Processing**.
3. HAKI prepares pseudonymisation and presents the privacy review.
4. The advocate approves or corrects the preparation.
5. The five specialised agents receive approved task-scoped pseudonymised inputs.
6. Verification and quality control run.
7. HAKI reconstructs identities before advocate presentation.
8. The advocate sees identity-resolved findings in the Evidence Ledger.
9. A new synthetic document is added and affected tasks are reprocessed with version history preserved.

Both stages require end-to-end synthetic testing before they are described as operational.
