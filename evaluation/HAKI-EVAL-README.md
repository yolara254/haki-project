# HAKI-EVAL v0.1.0

HAKI-EVAL is a small, reproducible evaluation harness for measuring supplied document-processing predictions against labelled references. It is designed to support research into privacy-conscious AI assistance for legal-document workflows.

**Scope:** synthetic evaluation records only.  
**Status:** initial research tool; not a production component and not a validation of HAKI's live platform.

## What it measures

- OCR text error: word error rate (WER) and character error rate (CER).
- Identifier detection: exact span-and-label precision, recall and F1.
- Structured extraction: exact field accuracy, missing fields, incorrect values and unexpected fields.
- Direct-string privacy leakage: whether supplied prohibited synthetic strings appear in supplied outputs.
- Human review: descriptive averages for optional 1–5 rubric scores.

The tool evaluates predictions supplied by a researcher. It does not itself perform OCR, identify personal information, pseudonymise documents, call an AI model or decide whether a legal summary is correct.

## Requirements

- Python 3.10 or newer.
- No third-party Python dependencies.

## Run

From the repository root:

```bash
python -m haki_eval --input examples/illustrative_records.jsonl --output reports/illustrative-report.json
```

Run tests:

```bash
python -m unittest discover -s tests -v
```

The example file is an illustrative smoke-test fixture, not a representative benchmark. Its output must not be presented as research findings.

## Input format

One JSON object per line (JSONL). Every record must have `"synthetic": true`, a `document_id` beginning with `SYN-`, and contain:

- `ocr.reference` and `ocr.prediction`
- `identifiers.reference` and `identifiers.prediction`
- `fields.reference` and `fields.prediction`

Optional sections:

- `privacy.prohibited_values`: synthetic strings that must not appear in output.
- `privacy.outputs`: outputs to scan for those strings.
- `human_review`: criterion-to-score object, with scores from 1 to 5.

Identifier spans use zero-based, half-open character offsets: `start` is inclusive and `end` is exclusive. Labels are compared case-insensitively.

**Important:** The `synthetic` flag and `SYN-` prefix are declarations, not proof that content is synthetic. Dataset authors remain responsible for verifying that all content is fictional before evaluation or publication.

## Interpretation

- WER/CER are aggregate edit rates; lower is better.
- Identifier precision/recall/F1 require exact start, end and label matches.
- Field extraction uses exact value equality. Any normalisation must be documented before use.
- Direct-string leakage checks are narrow. They do not detect paraphrases, indirect identifiers or contextual re-identification.
- Human-review averages are meaningful only when reviewers use a predefined rubric consistently.

## Safety and data handling

Never place real client records, privileged communications, real case numbers, identity mappings, credentials or production data in this repository or in public test runs. Any future non-synthetic evaluation requires separate documented legal authority and legal, ethical, security and data-protection review.

## Research status

No accuracy, privacy or time-saving performance claim is made by publishing this tool. Such claims require a versioned dataset, held-out evaluation, reproducible run instructions, error analysis and documented limitations.
