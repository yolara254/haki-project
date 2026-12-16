# HAKI advocate-led GPT legal intelligence flow

This diagram represents the intended HAKI processing workflow. The digital legal-assistance and case-management platform is operational. The GPT-powered Legal Intelligence Engine, advocate-approved privacy gate and end-to-end workflow remain in development and require synthetic testing and validation.

~~~mermaid
flowchart TD
    A["Person submits legal-assistance request and documents"] --> B["HAKI stores original documents unchanged"]
    B --> C["Advocate reviews request and original material"]
    C --> D{"Advocate authorises detailed processing?"}
    D -->|No| E["Continue human legal assessment"]
    D -->|Yes| F["Document extraction and OCR"]
    F --> G["Identifier detection and contextual re-identification assessment"]
    G --> H["Server-side case-scoped pseudonymisation"]
    H --> I["Privacy validation"]
    I -->|Failed| J["Hold for authorised correction"]
    I -->|Passed| K["Advocate reviews and corrects pseudonymised material"]
    K --> L{"Explicit advocate approval?"}
    L -->|No| J
    L -->|Yes| M["One GPT-powered Legal Intelligence Engine"]
    M --> N["Document Intelligence"]
    N --> O["Evidence Analysis"]
    O --> P["Chronology and Contradiction Analysis"]
    P --> Q["Kenyan Legal Research"]
    Q --> R["Adversarial Review"]
    R --> S["Independent Verification"]
    S --> T["Quality Control"]
    T --> U["Separate server-side identity reconstruction"]
    U --> V["Identity-resolved Evidence Ledger and advocate workspace"]
    V --> W["Advocate reviews, corrects and decides what to use"]
~~~

## Five analytical functions

The five functions are coordinated tasks performed by the same underlying GPT model, not five independent AI agents. The orchestrator manages task dependencies and structured outputs. Independent Verification and Quality Control are separate safeguards, not additional agents.

## Trust boundaries

- Original documents remain unchanged in private HAKI storage.
- OCR and text extraction are document-processing services, not AI agents.
- External AI receives only advocate-approved pseudonymised text and controlled source references.
- External AI does not receive original identifiable files or access to the identity-mapping vault.
- Identity reconstruction is a separate, permission-controlled server-side operation.
- Advocates receive identity-resolved findings and retain legal responsibility.
