# HAKI two-stage evidence intelligence flow

This diagram represents HAKI's defined two-stage intelligence architecture. The digital legal-assistance platform is operational; the automated intelligence components remain in development and require implementation and end-to-end validation.

~~~mermaid
flowchart TD
    A["Client, authorised staff or approved kiosk uploads document"] --> B["Existing HAKI upload and private original storage"]
    B --> C["Trusted extraction and OCR"]
    C --> D["Identifier detection and contextual re-identification assessment"]
    D --> E["Task-scoped pseudonymisation"]
    E --> F["Privacy validation"]
    F -->|Failed| G["Restricted privacy review"]
    F -->|Passed| H["Stage 1: Case Intake and Assessment Agent"]
    H --> I["Source and output verification"]
    I --> J["Server-side identity reconstruction"]
    J --> K["Identity-resolved preliminary case brief"]
    K --> L["Advocate representation decision"]
    L -->|More information| M["Additional intake"]
    L -->|Decline or refer| N["Retention, deletion or referral workflow"]
    L -->|Accept| O["Full Case Processing control"]
    O --> P["Case-scoped pseudonymisation and privacy review"]
    P -->|Correction| Q["Advocate correction and revalidation"]
    Q --> P
    P -->|Approved| R["Five Stage 2 analytical agents"]
    R --> S["Verification Engine"]
    S --> T["Quality Control Engine"]
    T --> U["Server-side identity reconstruction"]
    U --> V["Identity-resolved Evidence Ledger and advocate workspace"]
~~~

## Stage 1 — Preliminary Case Assessment

An authorised intake upload starts secure intake, extraction, OCR, identifier detection, contextual risk assessment, pseudonymisation and privacy validation. The Case Intake and Assessment Agent prepares an evidence-linked brief. Source checks and identity reconstruction finish before the brief reaches the advocate. The advocate sees actual names and identities and records the representation decision.

## Stage 2 — Full Case Processing

After accepting representation, the advocate initiates full analysis through the dedicated **Full Case Processing** control. HAKI prepares pseudonymisation and presents the privacy review. The advocate approves or corrects the preparation before the five specialised agents receive task-scoped pseudonymised content.

The agents are:
1. Document Intelligence Agent.
2. Evidence Analyst Agent.
3. Chronology and Contradiction Agent.
4. Kenyan Legal Research Agent.
5. Adversarial Review Agent.

Verification and quality control finish before automatic identity reconstruction. The advocate-facing Evidence Ledger and workspace display real names and identities, source references, uncertainty and limitations.

## Trust boundaries

- Original documents remain unchanged in private HAKI storage.
- Identifier detection and pseudonymisation run inside the trusted processing boundary.
- External AI providers receive only approved, task-scoped pseudonymised content.
- The token mapping vault is separate and unavailable to agents and external model providers.
- Identity reconstruction is a separate, permission-controlled server-side service.
- Advocates receive identity-resolved findings, not pseudonym-only reports.
- Advocates retain responsibility for legal interpretation and decisions.
