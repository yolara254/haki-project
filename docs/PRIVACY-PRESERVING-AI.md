# Privacy-preserving AI

**Status:** Research and design direction; AI processing is not live in production.

Legal documents may contain names, identity numbers, addresses, contact details, case references and sensitive narratives. Sending identifiable legal material to an external model can create confidentiality and data-protection risks.

## Proposed safeguards
1. Define a specific processing purpose.
2. Minimise information to what the task requires.
3. Detect direct and contextual identifiers.
4. Apply task-scoped pseudonymisation where appropriate.
5. Keep identity mappings separately protected.
6. Authorise each operation by user, case and purpose.
7. Exclude identity mappings, credentials and unnecessary source material from model inputs.
8. Validate structured outputs and source support.
9. Require advocate review before legal use.
10. Approve retention, deletion, backups and incident handling before enabling processing.

Pseudonymisation is not anonymisation. Context may still identify a person.

## Threats to evaluate
Missed identifiers in OCR, token collisions, contextual re-identification, prompt injection in documents, hallucinated legal facts, sensitive logging, mapping disclosure and cross-case contamination.

No specific external LLM provider or production model integration is asserted.
