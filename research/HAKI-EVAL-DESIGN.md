# HAKI-EVAL: research tool design

## Purpose

HAKI-EVAL is a standalone, public research tool for evaluating document-processing predictions against labelled synthetic legal-document records. It is intended to make evaluation methods transparent and reproducible without publishing HAKI's private application source code or using real client records.

## v0.1 scope

The first version accepts JSONL records marked `synthetic: true` and computes:
- OCR word error rate and character error rate.
- Exact identifier-span precision, recall and F1.
- Exact structured-field accuracy and error counts.
- Direct-string leakage checks against researcher-supplied synthetic values.
- Descriptive averages for optional human-review scores.

It emits a JSON report and includes a small illustrative fixture and unit tests.

## Explicit non-goals

Version 0.1 does not:
- perform OCR;
- detect identifiers;
- pseudonymise documents;
- call an LLM or other external model;
- determine legal correctness;
- establish production readiness;
- prove that privacy risk is zero.

Researchers must generate predictions separately and record the tool, model, configuration and preprocessing used.

## Next research increments

1. Add versioned dataset manifests and train/development/held-out split tooling.
2. Add language- and document-type-stratified reporting.
3. Add richer privacy tests, including context-sensitive manual review.
4. Add reviewer calibration and inter-rater agreement reporting.
5. Add paired manual-versus-assisted workflow timing analysis.
6. Add a model adapter only after privacy, security, legal and data-protection review.

No later increment should automatically authorise processing of real client documents or production deployment.
