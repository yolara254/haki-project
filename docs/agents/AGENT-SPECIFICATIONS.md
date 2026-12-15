# HAKI Evidence Intelligence Agent Specifications

## Agent architecture and status

HAKI's two-stage intelligence architecture uses **six specialised agent roles**:

- One Case Intake and Assessment Agent for Stage 1.
- Five specialised analytical agents for Stage 2.

The specifications define the system's agent architecture. Agent implementation and end-to-end validation remain in development. Synthetic case material is used for testing before any reliance in legal workflows.

## Stage 1 — Case Intake and Assessment Agent

**Trigger:** an authorised intake document upload after secure extraction, identifier detection, pseudonymisation and privacy validation.

**Purpose:** prepare an evidence-linked preliminary brief that helps an advocate understand a potential matter before deciding whether to accept representation.

**Responsibilities:**
- Summarise the nature of the matter and apparent legal-assistance need.
- Identify parties and entities using internal case-scoped tokens.
- Extract allegations, charges, claims and issues stated in uploaded documents.
- Summarise procedural history and important dates.
- Identify urgent matters, including custody-related concerns and upcoming court events.
- Identify missing documents and information.
- Flag inconsistencies, unclear passages and questions requiring clarification.
- Link every factual statement to the source document and page or passage.
- Distinguish source-recorded facts, allegations, client-reported information, inference and unresolved questions.
- Report OCR limitations, uncertainty and incomplete inputs.

**Output:** structured preliminary case brief, source-linked facts and allegations, procedural timeline, urgency flags, missing-information list, clarification questions, uncertainty and processing status.

**Boundary:** this agent does not decide whether representation is accepted, determine guilt or innocence, recommend a legal outcome, or make decisions about bail, liberty or legal rights. Its output undergoes source checks and server-side identity reconstruction before presentation to the authorised advocate.

## Stage 2 — Five specialised analytical agents

Stage 2 begins only after an advocate accepts representation, selects the dedicated **Full Case Processing** control and approves the case-scoped pseudonymisation review.

### 1. Document Intelligence Agent

**Purpose:** classify and structure documents after secure ingestion and trusted extraction.

**Responsibilities:** document classification; extraction quality assessment; candidate entity and event identification; paragraph and passage segmentation; duplicate detection; page-level traceability; unreadable or missing-page flags.

**Output:** document type, metadata, extracted passage references, candidate entities, dates and events, extraction confidence, warnings and processing status.

### 2. Evidence Analyst Agent

**Purpose:** create candidate evidence entries from source material.

**Responsibilities:** identify factual assertions; distinguish allegations, observations, opinions and documentary content; identify people and sources through internal pseudonymous references; identify supporting and contradicting passages; flag missing corroboration and evidential gaps.

**Output:** candidate proposition, evidence category, source references, related tokenised entities, evidential significance, supporting/contradicting links, uncertainty and review status.

### 3. Chronology and Contradiction Agent

**Purpose:** organise events and compare accounts without silently resolving differences.

**Responsibilities:** extract and normalise dates; create a source-linked timeline; compare accounts across documents; identify date, sequence, attribution and factual inconsistencies; distinguish exact, approximate, reported, inferred and missing dates.

**Output:** timeline events, contradiction candidates, paired source passages, possible explanations labelled as hypotheses, significance and review status.

### 4. Kenyan Legal Research Agent

**Purpose:** identify legal issues and retrieve potentially relevant Kenyan legal sources.

**Responsibilities:** map evidence-related issues to potentially relevant constitutional, statutory, procedural and evidentiary law; retrieve identifiable judgments and legislation; distinguish binding from persuasive authority; identify contrary authority; flag amendments, overruling or currency questions where verifiable.

**Preferred sources:** Kenya Law, official legislation and official court materials. Other sources are identified as such.

**Output:** issue, authority metadata, court or issuing body, citation/section, date, relevant passage, source URL, relevance explanation, contrary authority and verification status.

The agent does not invent a case name, citation, statutory section, quotation or legal principle. A search result or model recollection is not verification.

### 5. Adversarial Review Agent

**Purpose:** stress-test the emerging analysis.

**Responsibilities:** identify unsupported assertions, alternative interpretations, missing evidence, gaps in reasoning, potential opposing arguments, weaknesses in source reliability and legal authorities that undermine a proposed position.

**Output:** issue, affected proposition, supporting source references, possible opposing argument, significance, suggested follow-up, severity and advocate response status.

## Shared agent contract

Every agent:
- Receives only authorised, task-scoped, pseudonymised inputs.
- Never accesses the identity-mapping vault.
- Returns structured output with source document and page/passage references.
- Distinguishes source content, allegation, inference, hypothesis and suggested investigation.
- Reports uncertainty, missing inputs and processing limitations.
- Does not invent facts, quotations, citations or legal authorities.
- Includes job, agent, prompt and model version metadata.
- Fails explicitly rather than returning fabricated placeholder results.
- Treats uploaded documents as untrusted input and resists embedded prompt instructions.

## Identity reconstruction and advocate presentation

Agent outputs retain internal case-scoped tokens. After the applicable source checks, verification and quality-control steps, a separate server-side reconstruction service resolves those tokens through the protected mapping vault.

The preliminary Stage 1 brief is identity-resolved before advocate presentation. Stage 2 findings are identity-resolved after verification and quality control and before they reach the advocate-facing Evidence Ledger and workspace.

Advocates see real names and identities, not pseudonym-only reports. Agents and external model providers never receive the mapping vault.

## Agent coordination and professional boundaries

Agents exchange structured outputs through the Intelligence Orchestrator. They do not directly query unrestricted case tables or each other's private context. The orchestrator supplies minimum-necessary task information and stores outputs with source references.

The agents support advocates. They do not decide guilt, innocence, bail, sentencing, detention, entitlement to representation or other matters affecting liberty or legal rights.
