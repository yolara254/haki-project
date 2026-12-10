# HAKI-EVAL synthetic Kenyan legal-document seed corpus v0.1

**Status:** research seed corpus; synthetic text only; reference annotations only.  
**Size:** 25 fictional records (20 English, 5 Kiswahili).  
**Not a benchmark result:** no OCR engine or AI model predictions are included.

## Purpose

This small seed corpus supports development of a reproducible evaluation dataset for document-processing research relevant to Kenyan criminal-justice and legal-assistance workflows. It is intended to exercise document categorisation, text extraction, named-entity span handling, structured field extraction and missing-field interpretation.

## Contents

- `synthetic-legal-documents.jsonl`: one reference-only record per line.
- `schemas/synthetic-corpus-record.schema.json`: JSON Schema for this corpus format.
- `annotation-guide.md`: scope, label conventions and review requirements.

Each record contains a fictional source-text passage and human-authored reference annotations. Entity offsets are zero-based, start-inclusive and end-exclusive, measured against the exact `source_text` string. The fields object contains expected structured values for the fictional passage.

## Dataset composition

The 25 records cover illustrative intake, hearing, witness, bond, property, custody, court attendance, case status, referral, transfer, appeal and related workflow notes. There are 20 English and 5 Kiswahili examples. The set is intentionally small and uneven; it is a seed for schema and annotation workflow testing, not a representative sample of Kenyan legal documents or languages.

## Important boundaries

- Every person name and case reference is invented for this dataset.
- Locations and court names are included as contextual place labels; their appearance does not imply that any described event or case exists.
- No real client files, privileged communications, real case numbers, identity mappings, contact details or production data are included intentionally.
- These are text-only passages. They are not scans, images, OCR outputs, authentic court forms, legal advice or valid legal instruments.
- The annotations are initial reference labels and require independent human review before any scored evaluation.
- Do not copy reference fields into a prediction column and report the resulting perfect scores as model performance.
- The corpus does not establish legal correctness, privacy safety, production readiness or performance on real-world documents.

## Use with HAKI-EVAL

HAKI-EVAL v0.1 expects paired `reference` and `prediction` values. This corpus intentionally has no prediction values and therefore is **not directly consumable by the v0.1 CLI**. A future adapter should take model/OCR outputs generated independently, preserve the original reference annotations, and construct paired evaluation records without modifying the reference labels.

## Versioning

Freeze a corpus release before generating predictions. Record the corpus version, code commit, prediction tool/model version, prompt and preprocessing configuration, and all exclusions in any subsequent report.

## Annotation review status

The v0.1 reference annotations have **not** undergone independent semantic review. They are provisional, model-authored research scaffolding prepared for pipeline development. The mechanical span/structure audit does not establish semantic correctness. Reference labels remain provisional pending independent review; do not describe this release as a validated gold-standard benchmark or use its scores as evidence of legal-document accuracy.

The decision to proceed without reviewers is a workflow choice, not a waiver of this limitation. Any published evaluation must disclose that the references were not independently reviewed.
