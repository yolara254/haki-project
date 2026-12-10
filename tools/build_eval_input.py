"""Join independent system predictions to the provisional synthetic reference corpus.

Predictions are supplied by a researcher; this tool does not call OCR or AI.
"""
import argparse
import json
from pathlib import Path


def _read_jsonl(path):
    records = []
    with Path(path).open(encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            if not line.strip():
                continue
            try:
                item = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"Invalid JSON on line {line_number}: {exc.msg}") from exc
            if not isinstance(item, dict):
                raise ValueError(f"Line {line_number} must be a JSON object.")
            records.append(item)
    return records


def build_records(corpus_path, predictions_path):
    corpus = _read_jsonl(corpus_path)
    predictions = _read_jsonl(predictions_path)
    references_by_id = {}
    for record in corpus:
        document_id = record.get("document_id")
        if not isinstance(document_id, str) or not document_id.startswith("SYN-DOC-"):
            raise ValueError("Corpus contains an invalid synthetic document_id.")
        if document_id in references_by_id:
            raise ValueError(f"Duplicate corpus document_id: {document_id}")
        if record.get("synthetic") is not True:
            raise ValueError(f"{document_id} is not explicitly marked synthetic=true.")
        if not isinstance(record.get("source_text"), str):
            raise ValueError(f"{document_id} has no source_text.")
        reference = record.get("reference")
        if not isinstance(reference, dict):
            raise ValueError(f"{document_id} has no reference object.")
        references_by_id[document_id] = record

    predictions_by_id = {}
    for item in predictions:
        document_id = item.get("document_id")
        if not isinstance(document_id, str):
            raise ValueError("Every prediction must include a document_id.")
        if document_id in predictions_by_id:
            raise ValueError(f"Duplicate prediction document_id: {document_id}")
        if document_id not in references_by_id:
            raise ValueError(f"Prediction has unknown document_id: {document_id}")
        if not isinstance(item.get("ocr_text"), str):
            raise ValueError(f"{document_id} must include string ocr_text.")
        entities = item.get("entities")
        fields = item.get("fields")
        if not isinstance(entities, list) or not isinstance(fields, dict):
            raise ValueError(f"{document_id} must include entities (array) and fields (object).")
        for index, entity in enumerate(entities):
            if not isinstance(entity, dict) or not isinstance(entity.get("start"), int) or not isinstance(entity.get("end"), int) or not isinstance(entity.get("label"), str):
                raise ValueError(f"{document_id} prediction entity {index} must have integer start/end and string label.")
            if entity["start"] < 0 or entity["end"] <= entity["start"] or entity["end"] > len(item["ocr_text"]):
                raise ValueError(f"{document_id} prediction entity {index} has invalid offsets for ocr_text.")
        predictions_by_id[document_id] = item

    missing = sorted(set(references_by_id) - set(predictions_by_id))
    if missing:
        raise ValueError("Predictions are missing corpus records: " + ", ".join(missing))

    paired = []
    for document_id, reference in references_by_id.items():
        prediction = predictions_by_id[document_id]
        paired.append({
            "document_id": document_id,
            "synthetic": True,
            "ocr": {
                "reference": reference["source_text"],
                "prediction": prediction["ocr_text"],
            },
            "identifiers": {
                "reference": reference["reference"].get("entities", []),
                "prediction": prediction["entities"],
            },
            "fields": {
                "reference": reference["reference"].get("fields", {}),
                "prediction": prediction["fields"],
            },
        })
    return paired


def main(argv=None):
    parser = argparse.ArgumentParser(description="Pair independent predictions with HAKI-EVAL synthetic reference annotations.")
    parser.add_argument("--corpus", required=True, help="Reference-only corpus JSONL.")
    parser.add_argument("--predictions", required=True, help="Independent prediction JSONL.")
    parser.add_argument("--output", required=True, help="Paired HAKI-EVAL JSONL output.")
    args = parser.parse_args(argv)
    try:
        records = build_records(args.corpus, args.predictions)
        output = Path(args.output)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records), encoding="utf-8")
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(f"Created paired HAKI-EVAL input with {len(records)} records.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
