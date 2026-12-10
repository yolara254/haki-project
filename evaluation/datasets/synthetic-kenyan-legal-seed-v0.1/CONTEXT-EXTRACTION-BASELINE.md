# HAKI-EVAL context-cued extraction baseline v0.1

This experiment adds conservative, deterministic person and location span rules
to the existing case-reference/date baseline. It uses generic contextual cues
(e.g. role phrases such as "the accused" or "Mimi," and place cues such as
"at", "huko", or court-name forms). It does not contain record-ID-specific
rules and does not read reference annotations to generate predictions.

Run:

```bash
python -m tools.run_context_extraction_baseline \
  --corpus evaluation/datasets/synthetic-kenyan-legal-seed-v0.1/synthetic-legal-documents.jsonl \
  --output /tmp/haki-context-extraction-predictions.jsonl
```

The output includes entity spans only; structured fields remain empty. This
separates named-entity span experiments from the existing narrow
`case_reference` field baseline. The rules are not a general named-entity
recognition system and may miss names/places without the supported cues or
capture unrelated capitalised phrases. The corpus references have not
undergone independent semantic review, so comparisons are exploratory only.

The experiment reads supplied synthetic text. It does not perform OCR, call an
AI model, pseudonymise records, establish privacy protection, or enable AI in
the live HAKI platform. It must not be described as production functionality.
