# Synthetic corpus mechanical audit

Run from the repository root:

```bash
python -m tools.audit_synthetic_corpus
python -m tools.audit_synthetic_corpus --output reports/synthetic-corpus-audit.json
python -m unittest discover -s tests -v
```

The audit checks JSONL parsing, synthetic flags and identifiers, duplicate IDs, reference-only separation, non-empty structured fields, and entity span bounds. It does not decide whether an entity label or extracted field is semantically correct, whether the sample is representative, or whether legal language is accurate.

A successful mechanical audit must never be described as independent human annotation validation. At least two suitably qualified reviewers should independently check the reference labels and resolve disagreements before the corpus is used for scored research.
