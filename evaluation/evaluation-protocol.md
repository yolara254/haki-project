# HAKI-EVAL evaluation protocol

This protocol governs public evaluation work using synthetic legal-document records. HAKI-EVAL v0.1 evaluates supplied predictions; it does not generate OCR or AI predictions.

## 1. Prepare the dataset
1. Use synthetic records only and mark each record `synthetic: true`.
2. Record provenance, licence, document category, language and schema version.
3. Freeze a dataset version before evaluation.
4. Separate development and held-out test records before tuning.
5. Exclude real client records, privileged communications, real case numbers and identity mappings.

## 2. Prepare predictions
1. Record the prediction-generation tool and version.
2. Record OCR/model version, prompt, preprocessing and configuration where applicable.
3. Keep reference labels separate from prediction outputs.
4. Do not tune against held-out test records.

## 3. Run HAKI-EVAL
From the repository root:

```bash
python -m haki_eval --input examples/illustrative_records.jsonl --output reports/illustrative-report.json
python -m unittest discover -s tests -v
```

The example input is a format demonstration only. Do not cite its output as a benchmark result.

## 4. Review and report
1. Have reviewers score outputs with a predefined rubric.
2. Record errors, uncertainty, exclusions and disagreements.
3. Include date, dataset/version, code commit, sample mix, prediction-generation method, metrics, results, error analysis and known limitations.
4. Publish machine-readable reports and reproduction instructions.
5. Clearly separate measured results from proposed targets.

## 5. Deployment boundary

Passing a research evaluation does not authorise processing real client documents or enabling production AI. Any non-synthetic data use or production consideration requires separate legal, ethical, security and data-protection review, documented authority and appropriate institutional approval.


## Synthetic seed corpus (reference-only)

The repository also contains `evaluation/datasets/synthetic-kenyan-legal-seed-v0.1/`, a 25-record text-only seed corpus with reference annotations and no predictions. It is intentionally separate from the HAKI-EVAL v0.1 paired input format. Do not report scores by copying its reference values into prediction fields. Any adapter must preserve reference labels and accept independently generated predictions. The seed corpus requires independent annotation review and is not representative of real legal documents.
