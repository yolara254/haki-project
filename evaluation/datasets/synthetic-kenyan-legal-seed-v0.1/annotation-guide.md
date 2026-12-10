# Annotation guide

## Scope

Annotate only what is explicitly present in each fictional `source_text`. Do not infer facts, legal outcomes, missing dates, deadlines, guilt, eligibility or procedural validity.

## Record structure

- `document_id`: stable synthetic document identifier.
- `synthetic`: must be `true`; this declaration is not an automated proof of fictional provenance.
- `language`: `en` for English or `sw` for Kiswahili.
- `document_type`: descriptive workflow category, not a legal classification.
- `source_text`: exact text against which offsets are calculated.
- `reference.entities`: annotated character spans.
- `reference.fields`: expected structured values supported by the text.

## Entity labels

- `PERSON_FICTIONAL`: an invented person name appearing in the text.
- `CASE_REFERENCE_SYNTHETIC`: a synthetic case reference beginning `SYN-CASE-`.
- `DATE`: an explicitly written date.
- `LOCATION`: a location or court name explicitly written in the text.

Offsets are Unicode string character offsets, zero-based, start-inclusive and end-exclusive. The span must select the exact surface form in `source_text`. Do not annotate a value that is absent.

## Structured fields

Field names are document-specific and may include English or Kiswahili labels. Values must be grounded in the source text. If a date, deadline, outcome or detail is absent, use an explicit missing-value phrase only where the sample's reference fields already specify one; otherwise omit the field. Never infer a filing deadline from a decision date.

## Quality review

Before release, an independent reviewer should:
1. verify each passage is wholly fictional and contains no copied client material;
2. check every entity span against the exact text;
3. verify each structured field is directly supported;
4. check language and document-type labels;
5. record disagreements and corrections in a versioned change log.

## Prediction separation

Reference annotations are gold-label candidates, not system outputs. Generate predictions independently using a documented OCR/model/tool version. Never populate prediction fields by copying reference values. Keep held-out test records unavailable during prompt or model tuning.
