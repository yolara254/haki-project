# HAKI technical roadmap

## Integrated digital justice infrastructure

**Connecting people to justice. Equipping advocates with intelligence.**

HAKI is one connected platform: digital access to legal assistance, custodial kiosk feasibility and legal intelligence for advocates. The roadmap is grounded in the barriers people face when they cannot afford transport, live far from a legal-aid office or lose essential wages by taking time away from casual work. Small legal-aid teams also face limited staff, long case files, prison travel and limited research capacity.

The digital legal-assistance and case-management platform is operational. Kiosk work remains at feasibility and institutional-engagement stage. The GPT-powered Legal Intelligence Engine and its end-to-end privacy workflow remain in development.

## Workstream 1 — Digital access and case management

Continue improving the operational platform connecting people seeking legal assistance with advocates and authorised administrators.

- Improve legal-assistance intake and clarity of applicant information.
- Strengthen case records, timelines, document workflows and case-related communication.
- Improve advocate workflows for reviewing assigned matters and recording case activity.
- Improve administrative case allocation and oversight.
- Improve accessibility, reliability and usability.
- Gather structured feedback from people using the service and advocates.

**Intended outcome:** a dependable digital environment for requesting, managing and delivering legal assistance.

## Workstream 2 — Custodial kiosk access

YOLARA is exploring how HAKI kiosks could extend the same digital legal-assistance service into prisons and correctional facilities. Feasibility and institutional-engagement work concerns Nairobi Industrial Area Remand Prison. No operational kiosk or approved prison-wide deployment is claimed.

- Define an institutionally acceptable process for authorised kiosk access.
- Design a clear touchscreen journey for requesting legal assistance and submitting permitted information.
- Validate a locked-down Windows kiosk and restricted browser configuration.
- Assess controlled scanning and the local scanner integration design.
- Test session isolation, inactivity handling, sign-out and secure session teardown.
- Assess confidentiality, accessibility, connectivity, maintenance, support and institutional procedures.
- Document requirements and evidence needed before any controlled pilot.

**Intended outcome:** a documented, institutionally appropriate pathway for custodial digital access.

## Workstream 3 — Shared document and evidence foundation

Establish the trusted document and provenance model connecting case records to advocate intelligence.

- Reuse existing case and document identifiers.
- Preserve original documents unchanged.
- Extract text from digital documents and OCR scanned pages through trusted document-processing services.
- Preserve page- and passage-level references, extraction method, confidence and review history.
- Distinguish original source text, extracted text, advocate corrections, AI-generated propositions, external legal authorities and advocate annotations.
- Maintain an Evidence Ledger in which every analytical claim is traceable to source material.
- Represent incomplete, conflicting and unsupported information explicitly.

**Intended outcome:** reliable document preparation and a source-linked evidence foundation.

## Workstream 4 — Advocate-led privacy and pseudonymisation

Build and validate the privacy gate before any external AI processing.

- Detect direct identifiers and contextual combinations that could reveal identity.
- Apply consistent case-scoped pseudonymisation to extracted text.
- Store identity mappings in a separate protected server-side vault.
- Validate identifier coverage, token consistency, contextual disclosure risk and preservation of evidential meaning.
- Present proposed pseudonymisation to the advocate for review, correction and explicit approval.
- Block external AI processing when validation or approval is incomplete.
- Test cross-case isolation, unknown-name detection, output leakage and secure identity reconstruction.
- Keep original documents unchanged and authoritative.

**Intended outcome:** approved pseudonymised input for controlled AI analysis, with residual privacy risks visible.

## Workstream 5 — GPT-powered Legal Intelligence Engine

Build one GPT-powered engine that performs five specialised analytical functions through separate, coordinated tasks. Do not implement five independent AI agents solely to represent these functions.

### Five analytical functions

1. **Document Intelligence** — classify documents, identify purpose and structure, organise extracted information and locate relevant passages.
2. **Evidence Analysis** — identify candidate propositions and supporting or contradicting passages, evidentiary gaps and follow-up questions.
3. **Chronology and Contradiction Analysis** — construct source-linked timelines and identify unresolved inconsistencies.
4. **Kenyan Legal Research** — research relevant Kenyan law and judicial authorities using appropriate sources and traceable references.
5. **Adversarial Review** — test arguments, surface unsupported assertions, alternative interpretations and evidential or legal weaknesses.

### Orchestration and controls

- Coordinate tasks through the AI Intelligence Orchestrator.
- Pass only minimum-necessary, approved pseudonymised context between tasks.
- Preserve structured outputs, case isolation, task dependencies and processing versions.
- Run independent verification of quotations, page references, dates and citation metadata where deterministic checks are possible.
- Apply quality control for completeness, missing source links and unresolved failures.
- Reconstruct identities through a separate permission-controlled server-side service only after analysis and verification and before advocate presentation.
- Keep all outputs as drafts for advocate review.

**Intended outcome:** source-grounded analytical support without multiplying independent model agents or transferring legal judgment to AI.

## Workstream 6 — Evidence Ledger and advocate workspace

- Link every proposition to source documents, versions, pages and passages.
- Preserve supporting and contradicting material.
- Record chronology, legal research, adversarial observations and verification results.
- Distinguish source statements, allegations, inference, AI analysis and advocate conclusions.
- Preserve versions, corrections and review history.
- Display incomplete extraction, unresolved contradictions and failed checks.
- Present identity-resolved findings only to authorised advocates.
- Keep advocate analysis and legal strategy separate from client-facing information unless explicitly approved for release.

**Intended outcome:** one traceable evidence environment connecting document preparation, AI analysis and professional review.

## Workstream 7 — Privacy, security, accessibility and governance

- Test authentication, role design, database permissions and row-level security.
- Validate private storage, source integrity and document lifecycle controls.
- Threat-model prompt injection, contextual re-identification, sensitive logging and cross-case leakage.
- Protect identity mappings separately from pseudonymised material.
- Define retention and deletion for extracted text, intermediate outputs and reports.
- Define incident handling, backup and recovery procedures.
- Document data-protection responsibilities, lawful basis and purpose for each processing activity.
- Test shared-device risks and kiosk session controls before custodial use.
- Involve affected communities, advocates and institutional stakeholders.

**Intended outcome:** a defensible and usable system across online, custodial and advocate workflows.

## Workstream 8 — Evaluation with advocates and affected communities

Use synthetic Kenyan criminal-case files and controlled scenarios before any real-client AI processing.

- Measure extraction completeness and OCR limitations.
- Evaluate identifier detection, pseudonymisation leakage and contextual re-identification risk.
- Measure each analytical function separately: document classification, proposition/source-link accuracy, chronology and contradiction quality, legal citation validity and adversarial issue detection.
- Record false positives, missed information, unsupported assertions, citation errors and task failure rates.
- Evaluate source attribution and completeness of the Evidence Ledger.
- Involve practising advocates in assessing usefulness, correctness and review burden.
- Document limitations, corrections and design changes.
- Publish reproducible test instructions and aggregate results where safe.
- Use live case information or conduct custodial testing only after required legal, ethical, security and institutional approvals.

**Intended outcome:** measured evidence about access, usability, privacy protection, analytical usefulness and failure modes.

## Indicative 12-month development ambition

| Period | Focus | Intended milestone |
|---|---|---|
| Months 1–2 | Platform, access and security review | Validated user needs, threat model and baseline |
| Months 3–4 | Document extraction and evidence foundation | Synthetic document-processing workflow |
| Months 5–6 | Pseudonymisation and advocate approval | Tested privacy gate and identity-mapping controls |
| Months 7–8 | GPT engine and five analytical functions | Coordinated synthetic analysis workflow |
| Months 9–10 | Verification, quality control and Evidence Ledger | Source-grounded advocate-reviewable outputs |
| Months 11–12 | User, advocate and security evaluation | Evaluation report and next-stage decision |

The sequence depends on evidence, resourcing, partner participation, institutional engagement and evaluation findings. Privacy, access, security and stakeholder feedback remain continuous workstreams.

## Intended public-interest outputs

Subject to safety review and appropriate licensing, intended outputs include reusable architecture, a documented privacy gate, an evidence provenance model, synthetic test cases, evaluation methods, technical documentation and lessons about access barriers and responsible AI in criminal legal workflows.

## Delivery principles

- Keep access to justice as the organising purpose.
- Preserve the existing HAKI application; do not rebuild it as separate products.
- Treat custodial kiosks as a core access workstream.
- Use one GPT-powered engine with five specialised analytical functions.
- Keep legal judgment and decisions with advocates.
- Use synthetic data for development and evaluation.
- Do not claim accuracy, impact, kiosk operation, institutional approval or validated AI performance without documented evidence.
- Preserve access controls, case isolation and privacy safeguards.
