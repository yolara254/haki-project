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


## First CI baseline result (2026-12-10)

The first successful GitHub Actions run completed using Tesseract 5.5.0. It generated 25 page images and OCR predictions for all 25 records.

| Language | Records | WER | CER | Word edits | Character edits |
|---|---:|---:|---:|---:|---:|
| English | 20 | 0.4474% | 0.0735% | 4 | 4 |
| Kiswahili | 5 | 0.0000% | 0.0000% | 0 | 0 |

Configuration: page segmentation mode 6; 200 DPI; deterministic mild skew and light blur on selected pages. WER/CER are case-insensitive and whitespace-normalised using the current HAKI-EVAL implementation.

These are observed results on this small, clean, generated fixture set only. The zero error result for five Kiswahili examples must not be interpreted as general Kiswahili OCR accuracy. The English and Kiswahili samples are small, synthetic and not representative of real case files, low-quality scans, handwriting, stamps, photocopies or varied layouts. The results do not establish production readiness or OCR performance in prison/court settings.

The generated predictions and full machine-readable report are retained as the GitHub Actions artifact named `haki-eval-ocr-baseline` from workflow run #36. The run used source commit `5ece3f23f0afb8934afb768e8f7198607812a99c`. The report records the Tesseract version and configuration.
