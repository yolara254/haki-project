# HAKI Evidence Ledger

## Purpose

The Evidence Ledger is the persistent, source-linked record of candidate factual propositions extracted or developed from case documents. It is populated automatically as authorised documents enter HAKI's ingestion pipeline. It is not a manual spreadsheet and does not depend on an advocate creating each entry.

The ledger records what source material says, what an analytical component proposes it may mean, what checks have been performed and what an advocate has reviewed.

## Evidence entry model

A candidate entry should include:
- Stable evidence-entry identifier.
- Case identifier and source document identifier.
- Immutable source version or checksum reference.
- Page, paragraph, passage or location reference.
- Source quotation or extracted-text pointer.
- Candidate factual proposition.
- Classification: allegation, observation, testimony, documentary content, expert opinion, inference or other defined category.
- Associated pseudonymous entity references.
- Relevant event/date reference.
- Supporting and contradicting evidence links.
- Evidential significance and limitations.
- Origin: extraction, AI analysis, external authority or advocate annotation.
- Processing, agent, prompt and model version metadata where applicable.
- Verification state.
- Advocate review state and review history.

## Ledger states

Suggested states include draft, source_linked, verification_pending, verified_source_reference, verification_failed, requires_human_review, advocate_approved, advocate_corrected, advocate_rejected and superseded.

A verified source reference means that a particular reference or quotation check passed; it does not mean the underlying allegation is true or the proposition is judicially established.

## Automatic updates

When a new document is ingested, create candidate entries from its extracted content, link each entry to its original document and passage, compare candidate entities and propositions with existing entries, identify potential duplicates and contradictions, update affected timeline and analysis dependencies, mark affected prior findings for reassessment, and preserve old versions with a record of why a finding changed.

Do not silently overwrite an earlier finding or delete an AI finding because an advocate disagrees. Record the correction, decision, author and timestamp.

## Advocate workspace

The authorised advocate should be able to search, filter and sort entries; open the original source at the referenced page or passage; compare supporting and contradicting material; add annotations; correct AI-generated descriptions; approve, reject or mark an entry for investigation; record reasons; and view processing and verification history.

Clients must not gain access to internal advocate analysis or legal strategy merely because they can view their own case information.

## Verification and status

The ledger must distinguish original source material, extracted text, AI-generated proposition or interpretation, deterministic verification result, and advocate annotation or conclusion.

A model-generated proposition is not a verified fact. A source-reference check does not establish the truth of the proposition. The interface must show incomplete extraction, unresolved contradictions and failed checks.

## Reporting

A consolidated report may include the evidence register, chronology, contradictions, legal research, adversarial findings, verification results and advocate annotations. Every factual proposition must retain source references. Client-facing output requires explicit advocate selection and approval.
