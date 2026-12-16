# HAKI Evidence Intelligence Engine

## Advocate-led, GPT-powered and evidence-grounded legal intelligence

HAKI is developing one GPT-powered Legal Intelligence Engine to help authorised advocates manage and analyse document-intensive criminal cases. The same underlying GPT model performs five specialised analytical functions through coordinated tasks, rather than five independent AI agents.

The advocate reviews the request and original documents first. Detailed AI-assisted processing begins only after the advocate authorises the work, reviews the pseudonymised material and explicitly approves it.

## 1. Purpose

Grassroots legal-aid teams often work with limited staff, time, budgets and research capacity. HAKI's Evidence Intelligence Engine is designed to help advocates organise lengthy case files, examine evidence, construct chronologies, research Kenyan law and test developing arguments while preserving professional legal judgment.

## 2. Advocate-led document and privacy preparation

Original documents remain securely stored and unchanged. Document-processing services extract text and OCR scanned pages, preserving document/page references. These services are not AI agents and do not perform legal analysis.

A server-side privacy pipeline identifies direct identifiers and contextual risks, applies case-scoped pseudonymisation, validates the prepared text and presents it to the advocate. The advocate checks, corrects and explicitly approves the material. If validation or approval is incomplete, external AI processing does not proceed.

The GPT engine receives approved pseudonymised text and controlled source references only. It does not receive original identifiable files or the identity-mapping vault.

## 3. Five analytical functions

### 3.1 Document Intelligence

Classifies document type and purpose, understands structure, organises extracted information and locates relevant passages while preserving source references and extraction limitations.

### 3.2 Evidence Analysis

Identifies candidate factual propositions and links them to supporting and contradicting passages. It distinguishes allegations, witness accounts, documentary content, expert opinion and inference, and surfaces evidential gaps.

### 3.3 Chronology and Contradiction Analysis

Constructs source-linked timelines and identifies conflicting dates, sequences, descriptions and accounts. It preserves differences and uncertainty rather than silently selecting a version as true.

### 3.4 Kenyan Legal Research

Researches relevant Kenyan constitutional provisions, legislation, regulations and judicial decisions. It records traceable citations, identifies contrary authority and flags citations that cannot be verified.

### 3.5 Adversarial Review

Tests the developing analysis, identifies unsupported assertions, examines alternative interpretations and surfaces evidential, procedural or legal weaknesses for the advocate to consider.

## 4. Orchestration and independent controls

The **AI Intelligence Orchestrator** sequences analytical tasks, manages structured outputs, task dependencies and minimum-necessary case context. It is a backend coordination service, not an AI agent.

**Independent Verification** checks quotations, source references, dates and legal citation metadata where deterministic checks are possible. **Quality Control** checks task completeness, missing source links, failures and unresolved issues. These controls are not additional GPT agents, and model agreement is not independent verification.

## 5. Identity reconstruction and advocate presentation

The identity-to-token mapping remains in a separate protected server-side vault. GPT analytical tasks and external model providers do not access that vault.

After analysis, verification and quality control, a separate permission-controlled server-side service reconstructs identities for the authorised advocate. The Evidence Ledger and advocate workspace show actual names and identities, source references, uncertainty and limitations. Advocates do not manually decode pseudonyms.

## 6. Evidence Ledger

The Evidence Ledger distinguishes original source material, extracted text, AI-generated propositions, verification results and advocate annotations. Every factual proposition retains source-document and page/passage references. A checked source reference does not establish that an allegation is true.

## 7. Information and trust boundaries

- Original documents remain unchanged and authoritative.
- OCR and extraction are document-processing services, not AI agents.
- External AI receives advocate-approved pseudonymised text and controlled references only.
- The mapping vault is separate and unavailable to GPT tasks and model providers.
- Identity reconstruction is a separate, permission-controlled server-side service.
- Advocates receive identity-resolved findings and remain responsible for legal interpretation and decisions.
- Pseudonymisation reduces exposure but does not guarantee anonymity.

## 8. Failure handling

Failed extraction, uncertain identifiers, privacy-validation failures, missing advocate approval, model errors, incomplete outputs or failed verification remain visible and require authorised review. HAKI does not silently present incomplete work as complete or fall back to unpseudonymised external input.

## 9. Evaluation

Use synthetic Kenyan criminal-case material to evaluate each analytical function and the combined workflow. Measure source-link accuracy, missed information, false positives, contradictions, legal citation validity, unsupported assertions, privacy leakage, latency and cost. Publish methods, aggregate results and limitations where safe.

## 10. Professional boundaries

The engine produces analytical drafts and research support. It does not accept representation, determine guilt or innocence, decide pleas, bail, sentencing, detention or other matters affecting liberty or legal rights. Advocates retain responsibility for legal interpretation, advice, strategy and decisions.

## 11. Related documentation

- [HAKI reference architecture](../HAKI-REFERENCE-ARCHITECTURE.md)
- [Intelligence orchestration](../architecture/INTELLIGENCE-ORCHESTRATION.md)
- [Analytical function specifications](../agents/AGENT-SPECIFICATIONS.md)
- [Evidence Ledger](../evidence-ledger/EVIDENCE-LEDGER.md)
- [Privacy-preserving AI](../PRIVACY-PRESERVING-AI.md)
- [Platform status](../PLATFORM-STATUS.md)
