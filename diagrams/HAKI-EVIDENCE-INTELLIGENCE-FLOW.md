# HAKI evidence intelligence flow

This diagram represents the intended event-driven workflow. It is a conceptual reference, not a claim that every component is operational.

~~~mermaid
flowchart TD
    A["Client / authorised staff / approved kiosk uploads document"] --> B["Existing HAKI upload workflow"]
    B --> C["Private original document storage"]
    C --> D["Document-ingested event"]
    D --> E["Idempotent ingestion job"]
    E --> F{"Correct case association?"}
    F -->|No| G["Restricted pending-association queue"]
    F -->|Yes| H["Trusted text extraction and OCR where configured"]
    H --> I["Identifier and contextual-risk detection"]
    I --> J["Task-scoped pseudonymisation"]
    J --> K[("Separate protected token mapping vault")]
    J --> L["Intelligence orchestrator"]
    L --> M["Document Intelligence"]
    M --> N["Evidence Analyst"]
    N --> O["Chronology and Contradiction"]
    N --> P["Kenyan Legal Research"]
    O --> Q["Adversarial Review"]
    P --> Q
    Q --> R["Deterministic Verification"]
    R --> S["Quality Control"]
    S --> T[("Versioned Evidence Ledger")]
    T --> U["Authorised advocate review"]
    U --> V["Correct / approve / reject / request targeted analysis"]
~~~

## Key boundaries

- The original document remains in private HAKI storage.
- Identifier detection and pseudonymisation occur in a trusted processing boundary.
- The token mapping vault is separate and unavailable to agents.
- Agents receive only minimum-necessary pseudonymised content.
- The Evidence Ledger stores draft, source-linked findings and their review history.
- Advocates retain responsibility for legal interpretation and decisions.
