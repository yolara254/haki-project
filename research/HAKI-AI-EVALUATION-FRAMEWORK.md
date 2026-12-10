# HAKI AI evaluation framework

Evaluate OCR, identifier detection, pseudonymisation, structured extraction, summarisation, privacy leakage and human-review effort using synthetic legal-document data.

| Area | Metric |
|---|---|
| OCR | Word error rate (WER), character error rate (CER) |
| Identifier detection | Precision, recall and F1 by identifier class |
| Pseudonymisation | Replacement accuracy, missed identifiers, collisions |
| Extraction | Field-level exact and normalised accuracy |
| Summary | Factual support, material omissions, unsupported assertions |
| Privacy | Direct identifier leakage and contextual risk review |
| Human review | Total time, correction time, critical errors |

## Proposed initial targets — not achieved results
- Identifier detection precision: >=95%.
- Identifier detection recall: >=98%.
- OCR accuracy on benchmark subset: >=95%.
- Correct pseudonym replacement: >=98%.
- Direct identifiers in approved model inputs: zero observed in the test set.
- Advocate-rated summary quality: >=4/5.

A zero-observed-leakage result applies only to the tested sample and does not prove zero risk. Publish dataset versions, model/configuration versions, error analysis and limitations.
