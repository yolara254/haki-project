"""Context-cued person and location extraction baseline for synthetic text.

The rules use generic linguistic cues, not record IDs or reference annotations.
They read supplied text only; they do not perform OCR, call AI, or pseudonymise.
"""
import argparse
import json
import re
from pathlib import Path

CASE_REFERENCE_RE = re.compile(r"\\bSYN-CASE-\\d{4}\\b")
MONTHS = (
    "January|February|March|April|May|June|July|August|September|October|November|December|"
    "Januari|Februari|Machi|Aprili|Mei|Juni|Julai|Agosti|Septemba|Oktoba|Novemba|Desemba"
)
DATE_RE = re.compile(rf"\\b\\d{{1,2}}\\s+(?:{MONTHS})\\s+\\d{{4}}\\b", re.IGNORECASE)

# A name is emitted only when a nearby phrase explicitly signals a person role.
PERSON_CUES = (
    re.compile(r"\\b(?:I,|the accused,|accused,|witness,|client,|applicant,|"
               r"the named accused is|named accused is|the named party is|named party is|"
               r"the party is|the notice is addressed to|addressed to|under the name|"
               r"concerning|the fictional file concerning|the named person is|"
               r"the name is|name recorded as)\\s+([A-Z][a-z]+(?:[-'][A-Z]?[a-z]+)?"
               r"(?:\\s+[A-Z][a-z]+(?:[-'][A-Z]?[a-z]+)?){1,2})", re.IGNORECASE),
    re.compile(r"\\b(?:Mimi,|jina lililo kwenye arifa ni|jina lililotajwa ni|"
               r"jina ni|mwombaji|mhusika|shahidi)\\s+([A-Z][a-z]+"
               r"(?:\\s+[A-Z][a-z]+){1,2})", re.IGNORECASE),
)
LOCATION_CUES = (
    # Court names are captured as a single phrase, including the court descriptor.
    re.compile(r"\\b(?:[A-Z][a-z]+\\s+){0,3}(?:Law Courts|Mahakama ya Sheria ya [A-Z][a-z]+)\\b"),
    re.compile(r"\\b(?:at|in|from|to|location in|court location is|listed in|"
               r"recorded at|recorded in|meeting location in)\\s+"
               r"((?:[A-Z][a-z]+(?:[-'][A-Z]?[a-z]+)?)(?:\\s+[A-Z][a-z]+){0,2})\\b"),
    re.compile(r"\\b(?:huko|eneo la|mahali pa kurekodi mali)\\s+"
               r"((?:[A-Z][a-z]+)(?:\\s+[A-Z][a-z]+){0,2})\\b"),
)


def _spans(text, patterns, label):
    found = set()
    for pattern in patterns:
        for match in pattern.finditer(text):
            start, end = match.span(1) if match.lastindex else match.span()
            value = text[start:end]
            if value and value[0].isupper():
                found.add((start, end, label))
    return found


def extract(text):
    """Return sorted entity spans with offsets against the exact supplied text."""
    found = _spans(text, PERSON_CUES, "PERSON_FICTIONAL")
    found |= _spans(text, LOCATION_CUES, "LOCATION")
    found |= _spans(text, (CASE_REFERENCE_RE,), "CASE_REFERENCE_SYNTHETIC")
    found |= _spans(text, (DATE_RE,), "DATE")
    return [
        {"start": start, "end": end, "label": label}
        for start, end, label in sorted(found)
    ]


def run(corpus_path):
    records = []
    with Path(corpus_path).open(encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            if not line.strip():
                continue
            record = json.loads(line)
            if record.get("synthetic") is not True:
                raise ValueError(f"Line {line_number} is not marked synthetic=true.")
            source_text = record.get("source_text")
            if not isinstance(source_text, str):
                raise ValueError(f"Line {line_number} has no source_text.")
            records.append({
                "document_id": record["document_id"],
                "ocr_text": source_text,
                "entities": extract(source_text),
                "fields": {},
            })
    return records


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--corpus", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args(argv)
    try:
        records = run(args.corpus)
        output = Path(args.output)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(
            "".join(json.dumps(item, ensure_ascii=False) + "\\n" for item in records),
            encoding="utf-8",
        )
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        parser.error(str(exc))
    print(f"Created {len(records)} context-extraction prediction records.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
