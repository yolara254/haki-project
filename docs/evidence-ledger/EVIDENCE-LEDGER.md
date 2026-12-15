# HAKI Evidence Ledger

## Purpose

The Evidence Ledger is the persistent, source-linked record of information extracted or developed from case documents. It supports two distinct stages:

1. **Preliminary Evidence View:** supports an advocate's decision about whether to accept representation.
2. **Full Case Evidence Ledger:** supports detailed analysis after representation is accepted and the advocate initiates Full Case Processing.

The ledger distinguishes source material, extracted text, AI-generated propositions, verification results and advocate annotations. Every factual proposition retains a traceable source reference.

## Identity handling

Internal processing records use case-scoped pseudonymous entity references. The identity-to-token mapping remains in a separate protected vault.

Before the preliminary brief reaches an authorised advocate, HAKI reconstructs identities through a controlled server-side service. For full case analysis, identity reconstruction takes place after agent analysis, verification and quality control and before findings reach the advocate-facing ledger.

**The advocate-facing Evidence Ledger displays real names and identities, not pseudonyms.** Advocates do not manually decode tokens. Access to identity-resolved findings follows case assignment and role permissions.

## Preliminary Evidence View

Stage 1 records:
- Uploaded document and source identifiers.
- Extracted text and page/passage references.
- Parties and entities, internally tokenised during processing.
- Allegations, claims and statements appearing in the documents.
- Procedural events and dates.
- Initial factual propositions and their source references.
- Urgency flags.
- Missing information and clarification questions.
- OCR limitations, uncertainty and unresolved association or privacy issues.
- Identity-resolved advocate presentation status.

The Case Intake and Assessment Agent prepares the preliminary case brief. The view supports the advocate's representation decision; it does not decide whether representation is accepted.

## Full Case Evidence Ledger

Stage 2 is activated after representation is accepted and the advocate initiates the dedicated **Full Case Processing** control. The advocate approves the pseudonymisation review before external analytical processing.

The full ledger includes:
- Candidate evidence propositions.
- Supporting and contradicting source passages.
- Chronology and timeline events.
- Potential contradictions and unresolved differences.
- Legal research and authority references.
- Adversarial review observations.
- Verification and quality-control results.
- Evidential gaps and follow-up questions.
- Advocate annotations, corrections and decisions.
- Processing history and version relationships.

Agent outputs retain internal pseudonyms until analysis, verification and quality control are complete. HAKI reconstructs identities before the findings are displayed to the advocate.

## Evidence entry model

Each entry records:
- Stable evidence-entry identifier.
- Case identifier and source document identifier.
- Immutable source version or checksum reference.
- Page, paragraph, passage or location reference.
- Source quotation or extracted-text pointer.
- Candidate factual proposition.
- Classification: allegation, observation, testimony, documentary content, expert opinion, inference or other defined category.
- Internal case-scoped entity token references.
- Relevant event/date reference.
- Supporting and contradicting evidence links.
- Evidential significance and limitations.
- Origin: extraction, AI analysis, external authority or advocate annotation.
- Processing, agent, prompt and model version metadata where applicable.
- Verification state.
- Advocate review state and review history.
- Identity reconstruction status for the advocate-facing view.

## Ledger states

States include draft, source_linked, verification_pending, verified_source_reference, verification_failed, requires_human_review, identity_reconstruction_pending, identity_resolved, advocate_approved, advocate_corrected, advocate_rejected and superseded.

A verified source reference means that a particular reference or quotation check passed; it does not mean the underlying allegation is true or the proposition is judicially established.

## Updates and versioning

New documents enter secure intake and extraction. HAKI identifies affected entries, entities, timeline events and analysis dependencies. For represented matters, the advocate initiates full or targeted reprocessing under the case's applicable privacy approval.

The ledger preserves prior versions and records why a finding changed. It does not silently overwrite an earlier finding or delete an AI finding because an advocate disagrees. Corrections record the decision, author and timestamp.

## Advocate workspace

The authorised advocate workspace displays identity-resolved findings. The advocate workspace provides controls to:
- Search, filter and sort entries.
- Open the original source at the referenced page or passage.
- Compare supporting and contradicting material.
- Add annotations.
- Correct AI-generated descriptions.
- Approve, reject or mark an entry for investigation.
- Record reasons.
- View processing, verification and identity-reconstruction history.

Client access to their own case information does not grant access to internal advocate analysis or legal strategy.

## Verification and status

The ledger distinguishes original source material, extracted text, AI-generated proposition or interpretation, deterministic verification result, identity-resolved presentation and advocate annotation or conclusion.

A model-generated proposition is not a verified fact. A source-reference check does not establish the truth of the proposition. The interface displays incomplete extraction, unresolved contradictions, failed checks and unresolved identity references.

## Reporting

A consolidated report includes the evidence register, chronology, contradictions, legal research, adversarial findings, verification results and advocate annotations. Every factual proposition retains source references. Client-facing output requires explicit advocate selection and approval.
