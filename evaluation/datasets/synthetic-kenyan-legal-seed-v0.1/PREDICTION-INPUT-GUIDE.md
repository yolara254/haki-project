# Independent prediction input format

One JSON object per line. Each line must include:

- `document_id`: exact ID from the reference corpus.
- `ocr_text`: text returned by the OCR or document-text extraction system.
- `entities`: predicted spans in `ocr_text`, using zero-based start-inclusive/end-exclusive offsets and a string label.
- `fields`: predicted structured values.

Example (illustrative format only; not a measured HAKI output):

```json
{"document_id":"SYN-DOC-0001","ocr_text":"...system output...","entities":[],"fields":{}}
```

The prediction file must be generated independently. Do not copy reference annotations into prediction fields. Include every corpus document exactly once. Unknown, duplicate or missing document IDs are rejected.

## Provenance to record outside the prediction file

For every run, preserve the prediction tool/model name and version, date, configuration, prompt, preprocessing steps, language settings, operator, and any manual corrections. Do not mix manually corrected outputs with raw model outputs without clearly labelling them.

The adapter validates structural alignment and span bounds; it cannot verify prediction quality or reference-label correctness.
