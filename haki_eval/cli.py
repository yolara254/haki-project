"""Command-line entry point for HAKI-EVAL."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path

from .metrics import (
    field_extraction_metrics,
    human_review_metrics,
    privacy_leakage_metrics,
    span_detection_metrics,
    text_error_metrics,
)


def _load_records(path):
    records = []
    with Path(path).open("r", encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            if not line.strip():
                continue
            try:
                record = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"Invalid JSON on line {line_number}: {exc.msg}") from exc
            if not isinstance(record, dict):
                raise ValueError(f"Line {line_number} must contain a JSON object.")
            if record.get("synthetic") is not True:
                raise ValueError(
                    f"Line {line_number} is not explicitly marked synthetic=true. "
                    "HAKI-EVAL v0.1 accepts synthetic records only."
                )
            required = {"document_id", "ocr", "identifiers", "fields"}
            missing = required - set(record)
            if missing:
                raise ValueError(f"Line {line_number} is missing: {', '.join(sorted(missing))}")
            if not isinstance(record["document_id"], str) or not record["document_id"].startswith("SYN-"):
                raise ValueError(f"Line {line_number} document_id must use the SYN- prefix.")
            for section, keys in {
                "ocr": {"reference", "prediction"},
                "identifiers": {"reference", "prediction"},
                "fields": {"reference", "prediction"},
            }.items():
                if not isinstance(record[section], dict):
                    raise ValueError(f"Line {line_number} section '{section}' must be an object.")
                absent = keys - set(record[section])
                if absent:
                    raise ValueError(
                        f"Line {line_number} section '{section}' is missing: "
                        f"{', '.join(sorted(absent))}"
                    )
            records.append(record)
    if not records:
        raise ValueError("Input contains no evaluation records.")
    return records


def evaluate(records):
    return {
        "framework": "HAKI-EVAL",
        "version": "0.1.0",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "dataset": {
            "records": len(records),
            "synthetic_only": True,
            "document_ids": [record["document_id"] for record in records],
        },
        "metrics": {
            "ocr": text_error_metrics(
                (r["ocr"]["reference"], r["ocr"]["prediction"]) for r in records
            ),
            "identifier_detection": span_detection_metrics(
                (r["identifiers"]["reference"], r["identifiers"]["prediction"])
                for r in records
            ),
            "field_extraction": field_extraction_metrics(
                (r["fields"]["reference"], r["fields"]["prediction"]) for r in records
            ),
            "privacy": privacy_leakage_metrics(records),
            "human_review": human_review_metrics(records),
        },
        "limitations": [
            "The synthetic flag and SYN- identifier prefix are declarations, not proof that data is synthetic.",
            "This report evaluates supplied predictions; it does not run OCR or an AI model.",
            "OCR WER/CER are case-insensitive and whitespace-normalised.",
            "Identifier scores require exact start, end and label matches.",
            "Field extraction uses exact value matching; no legal interpretation is performed.",
            "Privacy checks detect only supplied direct strings, not contextual re-identification.",
            "Human-review scores are descriptive and depend on reviewer instructions and consistency.",
            "Synthetic results do not establish performance on real client documents or production systems.",
            "This framework does not assess legal correctness or replace qualified advocate review.",
        ],
    }


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="haki-eval",
        description="Evaluate supplied HAKI document predictions using synthetic records only.",
    )
    parser.add_argument("--input", required=True, help="Input JSONL file (all records must be synthetic).")
    parser.add_argument("--output", required=True, help="Path for the JSON evaluation report.")
    args = parser.parse_args(argv)
    try:
        records = _load_records(args.input)
        report = evaluate(records)
        output = Path(args.output)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(f"HAKI-EVAL report written to {args.output} ({len(records)} synthetic records).")
    return 0
