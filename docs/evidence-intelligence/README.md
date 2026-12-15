# HAKI Evidence Intelligence

## Purpose

The HAKI Evidence Intelligence Engine is a proposed advocate-only analytical layer within HAKI's integrated digital justice platform. It explores how privacy-preserving AI can help authorised legal professionals examine complex criminal case information while preserving traceability to the underlying evidence.

Its guiding question is:

> How can AI help legal professionals analyse complex criminal case information without losing the connection between an analytical claim and the actual evidence that supports it?

## Proposed capabilities

- Document intelligence for classification, OCR and structured extraction.
- An evidence ledger linking candidate claims to source documents, pages or passages.
- Chronology reconstruction and identification of potential contradictions.
- Kenyan legal research with verifiable source references.
- Adversarial review to surface gaps, assumptions and alternative interpretations.
- Independent verification for quotations, dates, calculations, citations and source references.

## Supporting services

The proposed architecture separates language-model tasks from deterministic services:

- **Intelligence orchestrator:** controls authorised jobs, dependencies, case context and processing.
- **Verification engine:** performs deterministic checks where possible and reports failures.
- **Quality control engine:** checks completeness, traceability and unresolved issues before outputs are presented.
- **Advocate review interface:** presents draft analysis, sources, uncertainty and verification status for professional review.

The five analytical roles described in the reference architecture are proposed design responsibilities. They should not be read as a claim that five independent agents are currently deployed.

## Non-negotiable boundaries

- The intelligence layer is for authorised legal professionals, not autonomous client-facing legal advice.
- AI does not determine guilt, innocence, bail, sentencing, detention or other matters affecting liberty or legal rights.
- Candidate claims must remain traceable to source material wherever possible.
- Unsupported, conflicting and unverified information must be identified.
- Original documents remain authoritative.
- Pseudonymisation is not anonymisation.
- Case isolation, least privilege, privacy and human accountability are required.
- Early development and evaluation should use synthetic data.

## Status

The Evidence Intelligence Engine is a development direction. Its components must be audited, designed, implemented and evaluated incrementally. See the [HAKI reference architecture](../HAKI-REFERENCE-ARCHITECTURE.md), [technical roadmap](../TECHNICAL-ROADMAP.md), [privacy-preserving AI principles](../PRIVACY-PRESERVING-AI.md) and [public-interest technology thesis](../PUBLIC-INTEREST-TECHNOLOGY-THESIS.md).

This repository is a public project showcase, not the production application codebase. No confidential client records, private case documents or production credentials belong here.
