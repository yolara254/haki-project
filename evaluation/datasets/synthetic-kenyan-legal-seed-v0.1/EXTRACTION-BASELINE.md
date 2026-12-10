# HAKI-EVAL deterministic extraction baseline v0.1

## Purpose

This experiment adds a small, reproducible rule-based baseline for a limited
subset of entity and structured-field extraction. It is designed to exercise
the prediction adapter and evaluation pipeline without copying reference
annotations into predictions.

## What it extracts

- Synthetic case references matching `SYN-CASE-####`, labelled
  `CASE_REFERENCE_SYNTHETIC`.
- Calendar-date spans using English month names and the Kiswahili month names
  represented in the seed corpus, labelled `DATE`.
- The `case_reference` structured field, when a matching case reference is
  present in the text.

The baseline preserves exact source-text offsets. It does not infer person
names, locations, courts, document categories, legal outcomes or missing
values. It does not perform OCR, call an AI model, or use the reference
annotations to generate predictions. The input text is the corpus's supplied
text passage, not an OCR transcript.

## Reproduction

```bash
python -m tools.run_extraction_baseline \
  --corpus evaluation/datasets/synthetic-kenyan-legal-seed-v0.1/synthetic-legal-documents.jsonl \
  --output /tmp/haki-extraction-predictions.jsonl

python -m tools.build_eval_input \
  --corpus evaluation/datasets/synthetic-kenyan-legal-seed-v0.1/synthetic-legal-documents.jsonl \
  --predictions /tmp/haki-extraction-predictions.jsonl \
  --output /tmp/haki-extraction-eval-input.jsonl

python -m tools.haki_eval \
  --input /tmp/haki-extraction-eval-input.jsonl
```

The final command name and options should be checked against the installed
HAKI-EVAL CLI version; the first two commands are the baseline and adapter
interfaces.

## Interpretation limits

The seed corpus contains 25 fictional records (20 English, 5 Kiswahili).
Its reference annotations have not undergone independent semantic review and
remain provisional. Any scores produced by comparing this baseline with those
references are exploratory diagnostics against provisional labels, not
validated benchmark results or evidence of performance on real Kenyan legal
documents.

The date rule is intentionally narrow and may miss valid formats, dates with
punctuation, numeric dates, or month spellings outside the implemented list.
The case-reference pattern is specific to the synthetic identifier format.
Person-name and location extraction are explicitly out of scope; empty outputs
for those classes must not be interpreted as successful privacy protection.
The baseline does not establish OCR quality, privacy safety, legal correctness,
or production readiness.
