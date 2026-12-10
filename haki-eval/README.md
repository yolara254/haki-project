# HAKI-EVAL

An open evaluation toolkit for privacy and reliability in AI-assisted legal document workflows.

HAKI-EVAL is a proposed independent research toolkit by YOLARA. It will evaluate OCR, identifier detection, pseudonymisation, structured extraction, summarisation and human review using synthetic legal-document data.

**Status:** Research starter, not a validated benchmark or production-ready legal AI system. No performance results are claimed. The current starter implements baseline metric utilities only.

## Implemented starter metrics
- Word error rate (WER) and character error rate (CER).
- Precision, recall and F1 for detection counts.
- JSON CLI output for reproducible metric calls.

## Planned modules
OCR, privacy leakage, pseudonymisation, extraction, summarisation, human review and reporting.

## Development
```bash
python -m pip install -e ".[dev]"
pytest
haki-eval ocr --reference "sample text" --hypothesis "sample text"
haki-eval detection --tp 8 --fp 2 --fn 2
```

Use synthetic data only. Do not place client records, privileged communications, identity mappings, credentials or production configurations in this repository.

Apache License 2.0. See `LICENSE`.
