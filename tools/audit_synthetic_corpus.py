"""Mechanical integrity audit for the HAKI-EVAL reference-only seed corpus.

This checks file structure and annotation offsets. It is not an independent
semantic annotation review and cannot establish that every label is correct.
"""
import argparse
import json
from pathlib import Path

DEFAULT_DATA = (
    Path(__file__).resolve().parents[1]
    / "evaluation" / "datasets" / "synthetic-kenyan-legal-seed-v0.1"
    / "synthetic-legal-documents.jsonl"
)


def audit(path=DEFAULT_DATA):
    records = []
    errors = []
    with Path(path).open(encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            if not line.strip():
                continue
            try:
                record = json.loads(line)
            except json.JSONDecodeError as exc:
                errors.append(f"line {line_number}: invalid JSON ({exc.msg})")
                continue
            if not isinstance(record, dict):
                errors.append(f"line {line_number}: record must be an object")
                continue
            records.append((line_number, record))

    seen = set()
    entity_count = 0
    field_count = 0
    for line_number, record in records:
        prefix = f"line {line_number} ({record.get('document_id', 'unknown')})"
        if record.get("synthetic") is not True:
            errors.append(f"{prefix}: synthetic must be true")
        document_id = record.get("document_id")
        if not isinstance(document_id, str) or not document_id.startswith("SYN-DOC-"):
            errors.append(f"{prefix}: invalid synthetic document_id")
        elif document_id in seen:
            errors.append(f"{prefix}: duplicate document_id")
        else:
            seen.add(document_id)

        source = record.get("source_text")
        reference = record.get("reference")
        if not isinstance(source, str) or not source.strip():
            errors.append(f"{prefix}: source_text must be non-empty text")
            source = ""
        if not isinstance(reference, dict):
            errors.append(f"{prefix}: reference must be an object")
            continue
        if "prediction" in record or "prediction" in reference:
            errors.append(f"{prefix}: prediction data must not be stored in the reference corpus")

        entities = reference.get("entities")
        if not isinstance(entities, list):
            errors.append(f"{prefix}: reference.entities must be a list")
            entities = []
        for index, entity in enumerate(entities):
            entity_count += 1
            if not isinstance(entity, dict):
                errors.append(f"{prefix}: entity {index} must be an object")
                continue
            start, end, label = entity.get("start"), entity.get("end"), entity.get("label")
            if not isinstance(start, int) or isinstance(start, bool) or not isinstance(end, int) or isinstance(end, bool):
                errors.append(f"{prefix}: entity {index} offsets must be integers")
                continue
            if start < 0 or end <= start or end > len(source):
                errors.append(f"{prefix}: entity {index} has out-of-range offsets")
                continue
            if not source[start:end].strip():
                errors.append(f"{prefix}: entity {index} selects empty whitespace")
            if not isinstance(label, str) or not label.strip():
                errors.append(f"{prefix}: entity {index} has no label")

        fields = reference.get("fields")
        if not isinstance(fields, dict):
            errors.append(f"{prefix}: reference.fields must be an object")
            fields = {}
        field_count += len(fields)
        for key, value in fields.items():
            if not isinstance(key, str) or not key.strip() or value is None or value == "":
                errors.append(f"{prefix}: field {key!r} has an empty key or value")

    summary = {
        "records": len(records),
        "unique_document_ids": len(seen),
        "entity_annotations": entity_count,
        "structured_fields": field_count,
        "errors": errors,
        "mechanical_checks_passed": not errors,
        "semantic_review_status": "NOT PERFORMED - requires independent human reviewers",
    }
    return summary


def main(argv=None):
    parser = argparse.ArgumentParser(description="Mechanically audit the HAKI-EVAL synthetic reference corpus.")
    parser.add_argument("--input", default=str(DEFAULT_DATA), help="Path to corpus JSONL.")
    parser.add_argument("--output", help="Optional path for a JSON audit report.")
    args = parser.parse_args(argv)
    result = audit(args.input)
    rendered = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        Path(args.output).parent.mkdir(parents=True, exist_ok=True)
        Path(args.output).write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    return 0 if result["mechanical_checks_passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
