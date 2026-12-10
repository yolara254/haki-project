# Metric definitions

- WER = (substitutions + deletions + insertions) / reference word count.
- CER = character edits / reference character count.
- Identifier detection: span-level true positives, false positives and false negatives; report precision, recall and F1.
- Pseudonymisation: correct replacements, missed identifiers, incorrect replacements, token collisions and unintended text changes.
- Extraction: field-level exact or justified normalised match; report missing and hallucinated fields separately.
- Summarisation: human rubric for factual support, completeness, contradiction and unsupported claims.
- Privacy: direct identifiers in prohibited destinations plus manual contextual re-identification review.

No finite test proves zero privacy risk.
