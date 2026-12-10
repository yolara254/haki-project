"""Exploratory error analysis against provisional synthetic reference annotations."""
import argparse
import json
from collections import Counter
from pathlib import Path


def read_jsonl(path):
    with Path(path).open(encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def analyze(corpus_path, predictions_path):
    corpus = read_jsonl(corpus_path)
    predictions = read_jsonl(predictions_path)
    refs = {r["document_id"]: r for r in corpus}
    preds = {r["document_id"]: r for r in predictions}
    if len(refs) != len(corpus) or len(preds) != len(predictions):
        raise ValueError("Duplicate document IDs are not allowed.")
    if set(refs) != set(preds):
        raise ValueError("Corpus and prediction document IDs must match exactly.")

    entity_counts = Counter()
    entity_errors = []
    field_counts = Counter()
    field_errors = []
    for doc_id, record in refs.items():
        if record.get("synthetic") is not True:
            raise ValueError(f"{doc_id} is not explicitly synthetic.")
        reference = record.get("reference", {})
        pred = preds[doc_id]
        ref_entities = {
            (e["start"], e["end"], e["label"].upper())
            for e in reference.get("entities", [])
        }
        pred_entities = {
            (e["start"], e["end"], e["label"].upper())
            for e in pred.get("entities", [])
        }
        tp = len(ref_entities & pred_entities)
        fp = len(pred_entities - ref_entities)
        fn = len(ref_entities - pred_entities)
        entity_counts.update({"tp": tp, "fp": fp, "fn": fn})
        for kind, items in (("false_positive", pred_entities - ref_entities),
                            ("false_negative", ref_entities - pred_entities)):
            for start, end, label in sorted(items):
                source = pred.get("ocr_text", "")
                entity_errors.append({
                    "document_id": doc_id,
                    "error": kind,
                    "label": label,
                    "span": source[start:end] if 0 <= start <= end <= len(source) else None,
                    "start": start,
                    "end": end,
                })

        ref_fields = reference.get("fields", {})
        pred_fields = pred.get("fields", {})
        for key in sorted(set(ref_fields) | set(pred_fields)):
            expected = ref_fields.get(key)
            actual = pred_fields.get(key)
            if key in ref_fields and key in pred_fields and expected == actual:
                field_counts["exact_match"] += 1
            else:
                field_counts["mismatch"] += 1
                if key not in pred_fields:
                    error = "missing_prediction"
                elif key not in ref_fields:
                    error = "unexpected_prediction"
                else:
                    error = "value_mismatch"
                field_errors.append({
                    "document_id": doc_id,
                    "field": key,
                    "error": error,
                    "reference": expected,
                    "prediction": actual,
                })

    tp, fp, fn = entity_counts["tp"], entity_counts["fp"], entity_counts["fn"]
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    field_total = field_counts["exact_match"] + field_counts["mismatch"]
    return {
        "status": "exploratory_only",
        "corpus_records": len(corpus),
        "entity_exact_span_label": {
            "true_positive": tp, "false_positive": fp, "false_negative": fn,
            "precision": precision, "recall": recall, "f1": f1,
            "errors": entity_errors[:100],
        },
        "fields_exact_value": {
            "exact_match": field_counts["exact_match"],
            "mismatch": field_counts["mismatch"],
            "total": field_total,
            "accuracy": field_counts["exact_match"] / field_total if field_total else 0.0,
            "errors": field_errors[:100],
        },
        "limitations": [
            "Reference annotations have not undergone independent semantic review.",
            "Scores are exploratory comparisons against provisional labels, not validated benchmark results.",
            "The extractor reads supplied synthetic text and does not perform OCR or call an AI model.",
            "The baseline intentionally omits person and location extraction; empty outputs do not demonstrate privacy protection.",
        ],
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description="Create exploratory HAKI-EVAL extraction error analysis.")
    parser.add_argument("--corpus", required=True)
    parser.add_argument("--predictions", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args(argv)
    try:
        report = analyze(args.corpus, args.predictions)
        output = Path(args.output)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        parser.error(str(exc))
    print(f"Created exploratory error analysis for {report['corpus_records']} records.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
