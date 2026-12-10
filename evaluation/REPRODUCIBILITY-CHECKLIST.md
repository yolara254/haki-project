# HAKI-EVAL reproducibility checklist

Use this checklist before describing an evaluation as a research result.

## Dataset
- [ ] Every record is synthetic and explicitly marked `synthetic: true`.
- [ ] Dataset version, licence, provenance and intended use are documented.
- [ ] Document types, languages and layout characteristics are described.
- [ ] Development and held-out test records are separated before tuning.
- [ ] No real client data, privileged communication, real case number or identity mapping is present.

## Evaluation
- [ ] HAKI-EVAL version and source commit are recorded.
- [ ] Prediction-generation method and all relevant model/OCR versions are recorded.
- [ ] Preprocessing, prompts and configuration versions are recorded where applicable.
- [ ] Metric definitions and matching rules are fixed before examining held-out results.
- [ ] All failed, excluded and malformed records are accounted for.
- [ ] Error examples are reviewed without exposing sensitive information.

## Human review
- [ ] Reviewers receive the same written rubric and instructions.
- [ ] Reviewer qualifications and number of reviewers are reported.
- [ ] Disagreements and adjudication method are documented.
- [ ] Time measurements include checking and correction, not only generation time.

## Reporting
- [ ] Report includes date, dataset version, code commit and sample composition.
- [ ] Results are separated from proposed targets.
- [ ] Limitations and uncertainty are stated.
- [ ] Synthetic results are not generalised automatically to real-world performance.
- [ ] No claim of zero privacy risk is made from a finite test.
