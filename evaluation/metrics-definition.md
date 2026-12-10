# HAKI evaluation metric definitions

## Implemented in HAKI-EVAL v0.1

- **WER:** word-level edit distance divided by reference word count. The implementation case-folds text and normalises whitespace before comparison.
- **CER:** character-level edit distance divided by reference character count, using the same normalisation.
- **Identifier detection:** exact span-and-label true positives, false positives and false negatives; report precision, recall and F1. Offsets are zero-based, with inclusive start and exclusive end.
- **Structured extraction:** exact field-value matches divided by reference field count; report missing, incorrect and unexpected fields.
- **Direct-string privacy check:** count supplied prohibited synthetic strings found as substrings in supplied output text. This does not detect paraphrases, indirect identifiers or contextual re-identification.
- **Human review:** descriptive mean of optional 1–5 rubric scores by criterion. The rubric, reviewer qualifications and reviewer agreement must be reported separately.

## Research metrics requiring additional implementation or manual study

- **Pseudonymisation:** correct replacements, missed identifiers, incorrect replacements, token collisions and unintended text changes.
- **Summarisation:** human rubric for factual support, completeness, contradiction, material omissions and unsupported claims.
- **Contextual privacy:** manual re-identification review and assessment of indirect identifiers.
- **Human review effort:** total time, correction time, critical errors and omissions in a paired manual-versus-assisted study.

## Interpretation

Lower WER/CER is better. Higher identifier precision, recall, F1 and extraction accuracy are generally better, but aggregate scores must be accompanied by error analysis and class/document breakdowns.

A zero-observed direct-string leakage count applies only to the tested synthetic records and the specific check performed. No finite test proves zero privacy risk.
