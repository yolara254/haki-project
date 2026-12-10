"""Deterministic, deliberately narrow entity/field extraction baseline.

This baseline extracts synthetic case references and calendar-date spans from
provided text. It does not perform OCR, infer people or locations, or call AI.
"""
import argparse
import json
import re
from pathlib import Path

CASE_REFERENCE_RE = re.compile(r"\bSYN-CASE-\d{4}\b")
MONTHS = (
    "January|February|March|April|May|June|July|August|September|October|November|December|"
    "Januari|Februari|Machi|Aprili|Mei|Juni|Julai|Agosti|Septemba|Oktoba|Novemba|Desemba"
)
DATE_RE = re.compile(rf"\b\d{{1,2}}\s+(?:{MONTHS})\s+\d{{4}}\b", re.IGNORECASE)


def extract(text):
    """Return predictions with offsets measured against the exact input text."""
    entities = []
    for pattern, label in (
        (CASE_REFERENCE_RE, "CASE_REFERENCE_SYNTHETIC"),
        (DATE_RE, "DATE"),
    ):
        for match in pattern.finditer(text):
            entities.append({
                "start": match.start(),
                "end": match.end(),
                "label": label,
            })
    entities.sort(key=lambda item: (item["start"], item["end"], item["label"]))
    fields = {}
    case_match = CASE_REFERENCE_RE.search(text)
    if case_match:
        fields["case_reference"] = case_match.group(0)
    return entities, fields


def run(corpus_path):
    records = []
    with Path(corpus_path).open(encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            if not line.strip():
                continue
            record = json.loads(line)
            if record.get("synthetic") is not True:
                raise ValueError(f"Line {line_number} is not marked synthetic=true.")
            text = record.get("source_text")
            if not isinstance(text, str):
                raise ValueError(f"Line {line_number} has no source_text.")
            entities, fields = extract(text)
            records.append({
                "document_id": record["document_id"],
                "ocr_text": text,
                "entities": entities,
                "fields": fields,
            })
    return records


def main(argv=None):
    parser = argparse.ArgumentParser(description="Run the deterministic HAKI-EVAL extraction baseline.")
    parser.add_argument("--corpus", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args(argv)
    try:
        records = run(args.corpus)
        output = Path(args.output)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(
            "".join(json.dumps(item, ensure_ascii=False) + "\n" for item in records),
            encoding="utf-8",
        )
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        parser.error(str(exc))
    print(f"Created {len(records)} independent extraction prediction records.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
