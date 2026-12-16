# HAKI GPT Legal Intelligence Engine — analytical function specifications

## Purpose and status

HAKI uses one GPT-powered Legal Intelligence Engine. The same underlying GPT model performs five specialised analytical functions through separately instructed, coordinated processing tasks. The functions are not five independent AI agents and do not require separate model instances.

The specifications define task responsibilities, expected outputs and dependencies. They do not imply that the end-to-end engine is operational. Implementation and validation remain in development.

## Advocate-led release gate

An advocate reviews the request and original documents, assesses the matter and authorises detailed processing. HAKI performs text extraction and OCR, identifier detection, contextual risk assessment, pseudonymisation and privacy validation. The advocate checks and approves or corrects the pseudonymised material. External AI processing remains blocked until validation and explicit advocate approval are complete.

The engine receives only approved pseudonymised text and controlled source references. It has no access to original identifiable files or the protected identity-mapping vault.

## Five analytical functions

### 1. Document Intelligence

**Purpose:** Understand and organise extracted, pseudonymised case-document content.

**Responsibilities:**
- Classify document type and likely purpose.
- Identify structure, sections, parties by pseudonymous reference and procedural details.
- Organise extracted information and locate relevant passages.
- Identify unreadable, incomplete or ambiguous extracted text.
- Preserve page and passage references.
- Distinguish document content from allegations, submissions, observations and other statement types.

**Output:** Structured document inventory, classifications, relevant passages, extraction limitations and source references.

### 2. Evidence Analysis

**Purpose:** Identify candidate factual propositions and their evidential support.

**Responsibilities:**
- Extract candidate propositions from approved source text.
- Link each proposition to supporting and contradicting passages.
- Distinguish allegations, witness accounts, documentary content, expert opinion and inference.
- Identify evidential gaps, source limitations and matters requiring investigation.
- Preserve conflicting accounts without silently resolving them.
- Record uncertainty and provenance.

**Output:** Source-linked proposition register, supporting and contradicting material, gaps and follow-up questions.

### 3. Chronology and Contradiction Analysis

**Purpose:** Organise events and identify unresolved differences across the case material.

**Responsibilities:**
- Construct a chronology using source-supported dates and permitted date transformations.
- Link events to source documents and page or passage references.
- Identify inconsistent dates, sequences, accounts and descriptions.
- Distinguish genuine contradictions from differences that may be explained by context.
- Flag uncertain, missing or relative dates for advocate review.
- Never silently select one conflicting version as true.

**Output:** Source-linked timeline, contradiction register, unresolved sequence issues and questions for investigation.

### 4. Kenyan Legal Research

**Purpose:** Support advocates with traceable research into applicable Kenyan law.

**Responsibilities:**
- Identify legal issues arising from the advocate-approved case context.
- Research relevant constitutional provisions, statutes, regulations and judicial decisions.
- Record court, case name, citation, date, proposition and source location where available.
- Distinguish binding authority, persuasive authority, legislation and secondary commentary.
- Identify contrary, limiting or subsequent authority.
- Flag unavailable, incomplete or unverified citations.
- Never present model recollection as verified legal research.

**Output:** Research memorandum with legal issues, authorities, propositions, source references, contrary authority and verification status.

### 5. Adversarial Review

**Purpose:** Challenge the developing analysis and identify weaknesses before the advocate relies on it.

**Responsibilities:**
- Identify unsupported or overstated propositions.
- Test alternative interpretations and plausible opposing arguments.
- Identify evidential, procedural and legal gaps.
- Examine source reliability, inconsistencies and assumptions.
- Identify authorities that qualify or undermine a proposed position.
- Distinguish confirmed source conflicts from analytical possibilities.
- Recommend questions for further investigation, not legal decisions.

**Output:** Adversarial review note identifying weaknesses, alternative interpretations, risks and questions for advocate consideration.

## Orchestration and quality controls

The **AI Intelligence Orchestrator** coordinates these functions as a sequence of controlled tasks. It manages dependencies, minimum-necessary task context, structured outputs, case isolation, processing state and recovery. Tasks run concurrently only where their inputs and dependencies permit.

Independent Verification checks deterministic properties such as quotations against source text, document/page references, dates, arithmetic and legal citation metadata where possible. Quality Control checks completeness, missing source links, task failures and unresolved verification results. These are control processes, not additional AI agents and not substitutes for human review.

A separate server-side identity reconstruction service resolves pseudonyms only after analysis and verification, following case-level authorisation checks. No analytical task or external model provider receives mapping-vault access.

## Common output requirements

Every analytical output must:
- Identify the task and processing version.
- Retain document and page/passage source references.
- Distinguish source material, allegation, inference and model-generated interpretation.
- Preserve uncertainty, conflicting accounts and missing information.
- Avoid inventing facts, authorities, quotations or citations.
- Remain a draft for advocate review.
- Make incomplete or failed checks visible.
- Avoid conclusions on guilt, innocence, plea, bail, sentencing, detention or other legal decisions.

## Evaluation requirements

Use synthetic Kenyan criminal-case files to evaluate each function independently and the full workflow. Record task-level accuracy, source-link precision, missed information, false positives, unsupported assertions, citation validity, failure handling, latency and cost. Include adversarial examples, OCR errors, contextual identity clues and conflicting accounts. Evaluation results and limitations must be published before any claim of validated legal-intelligence performance.

The advocate remains responsible for professional interpretation, advice, strategy and decisions.