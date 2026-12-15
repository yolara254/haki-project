# HAKI Evidence Intelligence Agent Specifications

## Status

These are the five proposed analytical agent roles in HAKI's Evidence Intelligence Engine. This specification does not claim that five deployed agents currently exist. Each agent must be implemented and evaluated against synthetic case material before being relied upon in legal workflows.

## Shared agent contract

Agents are scheduled by the backend orchestrator as part of the automatic upload-triggered pipeline; they must not wait for an advocate to manually start routine analysis. An advocate may request additional targeted analysis as a separate follow-up. Every agent must receive only authorised, task-scoped, pseudonymised inputs; never access the identity mapping vault; return structured output with source document and page/passage references; distinguish source content, inference, hypothesis and recommended investigation; report uncertainty and missing inputs; avoid inventing facts, quotations, citations or legal authorities; include job, agent, prompt and model version metadata; and fail explicitly rather than returning fabricated placeholder results.

## 1. Document Intelligence Agent

**Purpose:** classify and structure documents after secure ingestion and trusted extraction.

**Responsibilities:** document classification; extraction quality assessment; candidate entity and event identification; paragraph and passage segmentation; duplicate detection; page-level traceability; unreadable or missing-page flags.

**Output:** document type, metadata, extracted passage references, candidate entities, dates and events, extraction confidence, warnings and processing status.

## 2. Evidence Analyst Agent

**Purpose:** create candidate evidence entries from source material.

**Responsibilities:** identify factual assertions; distinguish allegations, observations, opinions and documentary content; identify the person or source using pseudonymous references; identify supporting and contradicting passages; flag missing corroboration and evidential gaps.

**Output:** candidate proposition, evidence category, source references, related entities, evidential significance, supporting/contradicting links, uncertainty and review status.

## 3. Chronology and Contradiction Agent

**Purpose:** organise events and compare accounts without silently resolving differences.

**Responsibilities:** extract and normalise dates; create a source-linked timeline; compare accounts across documents; identify date, sequence, attribution and factual inconsistencies; distinguish exact, approximate, reported, inferred and missing dates.

**Output:** timeline events, contradiction candidates, paired source passages, possible explanations explicitly labelled as hypotheses, significance and review status.

## 4. Kenyan Legal Research Agent

**Purpose:** identify legal issues and retrieve potentially relevant Kenyan legal sources.

**Responsibilities:** map evidence-related issues to potentially relevant constitutional, statutory, procedural and evidentiary law; retrieve identifiable judgments and legislation; distinguish binding from persuasive authority; identify contrary authority; flag amendments, overruling or currency questions where verifiable.

**Preferred sources:** Kenya Law, official legislation and official court materials. Other sources must be identified as such.

**Output:** issue, authority metadata, court or issuing body, citation/section, date, relevant passage, source URL, relevance explanation, contrary authority and verification status.

The agent must never invent a case name, citation, statutory section, quotation or legal principle. A search result or model recollection is not itself verification.

## 5. Adversarial Review Agent

**Purpose:** stress-test the emerging analysis.

**Responsibilities:** identify unsupported assertions, alternative interpretations, missing evidence, gaps in reasoning, potential opposing arguments, weaknesses in source reliability and legal authorities that may undermine a proposed position.

**Output:** issue, affected proposition, supporting source references, possible opposing argument, significance, suggested follow-up, severity and advocate response status.

## Agent coordination and boundaries

The agents exchange structured outputs through the orchestrator. They do not directly query unrestricted case tables or each other's private context. The orchestrator supplies the minimum required information and stores outputs with source references.

The agents support advocates. They do not decide guilt, innocence, bail, sentencing, detention, entitlement to representation or other matters affecting liberty or legal rights.
