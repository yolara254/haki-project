# HAKI-EVAL synthetic OCR baseline v0.1

## Purpose

Render the existing 25-record synthetic text corpus into reproducible page images and measure a named OCR engine against the exact source text. This is a narrow OCR text-recognition experiment, not a complete legal-document intelligence evaluation.

## Baseline

- Engine: Tesseract OCR (version captured in the generated report).
- English records: Tesseract `eng` language data.
- Kiswahili records: Tesseract `swa` language data.
- Page segmentation: `--psm 6`.
- Rendering: 200 DPI, DejaVu Sans, deterministic mild page skew and light blur on selected records.
- Inputs: the 25 existing fictional text passages (20 English, 5 Kiswahili).
- Outputs: OCR predictions JSONL and per-language WER/CER report.

The renderer writes PNG files locally at experiment time. It does not add binary page images to the repository.

## Run locally

Install Tesseract with the English and Kiswahili language packs, install Pillow, then run:

```bash
python -m pip install Pillow
python -m tools.run_ocr_baseline --output-dir artifacts/haki-eval-ocr-baseline
```

The command requires Tesseract language data `eng` and `swa`. It fails clearly if either is unavailable.

## Outputs

- `scans/SYN-DOC-*.png`: generated page-image fixtures.
- `predictions.jsonl`: independent OCR text outputs, with entity and field predictions deliberately empty.
- `baseline-report.json`: engine version, configuration, corpus size and WER/CER split by source language.

## Interpretation and limitations

- WER/CER are case-insensitive and whitespace-normalised by the current HAKI-EVAL metric implementation.
- The 25 passages are short synthetic text, not authentic legal documents or representative scans.
- Mild skew/blur is a controlled fixture condition, not a validated model of prison, courthouse or client-submitted scanning conditions.
- The reference annotations have not undergone independent semantic review. The OCR text comparison uses the original `source_text` string as the transcription reference.
- Entity and structured-field predictions are intentionally empty. Do not interpret this OCR-only run as named-entity recognition, structured extraction, privacy performance, legal accuracy, or production HAKI capability.
- No real client documents, privileged material or production records are used.
- The result is a baseline for pipeline development, not evidence of production readiness.

## Reproducibility

Record the Git commit, Tesseract version, language-data versions, operating system, Python version and generated report with any publication or grant application. Do not compare results across environments without recording these details.
