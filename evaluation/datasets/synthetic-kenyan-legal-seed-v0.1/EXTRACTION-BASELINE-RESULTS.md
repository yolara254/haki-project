# HAKI-EVAL extraction baseline: first exploratory run

**Run:** GitHub Actions workflow run 52  
**Run ID:** 48510207924  
**Commit:** 2bfebe95a31bb656c722c3e8056576158f287ddc  
**Corpus:** 25 fictional text records (20 English, 5 Kiswahili)

## Output

The deterministic extractor generated 25 independent prediction records. Against the current provisional reference annotations, the exact span-and-label comparison reported:

| Measure | Result |
|---|---:|
| True-positive entity spans | 48 |
| False-positive entity spans | 5 |
| False-negative entity spans | 49 |
| Precision | 90.57% |
| Recall | 49.48% |
| F1 | 0.6400 |

All five false positives were date spans. The false negatives consisted of 25 `PERSON_FICTIONAL` spans and 24 `LOCATION` spans, which the baseline intentionally does not extract.

For structured fields, 23 of 148 reference fields matched exactly (15.54%); 125 were mismatches, including 100 fields for which the baseline supplied no prediction. The baseline currently emits only `case_reference`, so this is expected and demonstrates the limited field coverage rather than a general extraction system result.

## Interpretation

These figures are a diagnostic of this narrow ruleset against the current corpus annotations. They are not validated benchmark scores: the reference annotations have not undergone independent semantic review, the dataset is small and synthetic, and the extractor operates on supplied text rather than OCR output.

The high entity precision alongside lower recall is consistent with a conservative extractor that recognises the synthetic case-reference format and a subset of date expressions but omits person and location classes. The five date false positives also show that recognising a date-shaped string is not the same as identifying which date is relevant to a particular field.

## Reproducibility

The workflow uploaded the full JSON error report as the `haki-eval-extraction-analysis` artifact for run 52. It contains document-level false-positive, false-negative and field-mismatch examples. The artifact is retained by GitHub Actions subject to its retention period.

No real legal documents were used. This experiment does not demonstrate production readiness, legal accuracy, privacy protection, or AI functionality in the live HAKI platform.
