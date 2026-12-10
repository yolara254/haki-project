# HAKI-EVAL extraction baseline and error analysis v0.1

Run the deterministic extractor and generate independent prediction records:

```bash
python -m tools.run_extraction_baseline \
  --corpus evaluation/datasets/synthetic-kenyan-legal-seed-v0.1/synthetic-legal-documents.jsonl \
  --output /tmp/haki-extraction-predictions.jsonl
```

Generate an exploratory error report:

```bash
python -m tools.analyze_extraction_baseline \
  --corpus evaluation/datasets/synthetic-kenyan-legal-seed-v0.1/synthetic-legal-documents.jsonl \
  --predictions /tmp/haki-extraction-predictions.jsonl \
  --output /tmp/haki-extraction-error-analysis.json
```

The report calculates exact span-and-label entity precision, recall and F1,
plus exact-value structured-field accuracy. It lists false-positive,
false-negative, missing-field and value-mismatch examples.

**Interpretation:** the 25-record reference annotations have not undergone
independent semantic review. Scores are exploratory comparisons against
provisional labels, not validated benchmark results. This baseline reads
supplied synthetic text; it does not perform OCR, call an AI model, or infer
people and locations. Empty person/location outputs are not evidence of
privacy protection. No production HAKI AI capability is enabled by this work.
