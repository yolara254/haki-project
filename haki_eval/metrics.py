"""Transparent baseline metrics for HAKI-EVAL.

These functions evaluate supplied reference/prediction pairs. They do not call
models, perform OCR, detect identifiers, or pseudonymise documents.
"""
from collections import Counter, defaultdict
import re


def _normalise_text(value):
    return " ".join(str(value).casefold().split())


def edit_distance(reference, prediction):
    """Return Levenshtein edit distance using O(min(n, m)) memory."""
    a, b = list(reference), list(prediction)
    if len(a) < len(b):
        a, b = b, a
    previous = list(range(len(b) + 1))
    for i, left in enumerate(a, start=1):
        current = [i]
        for j, right in enumerate(b, start=1):
            current.append(min(
                current[j - 1] + 1,
                previous[j] + 1,
                previous[j - 1] + (left != right),
            ))
        previous = current
    return previous[-1]


def text_error_metrics(pairs):
    """Aggregate case-insensitive WER and CER across all supplied pairs."""
    word_edits = word_total = char_edits = char_total = 0
    for reference, prediction in pairs:
        ref = _normalise_text(reference)
        pred = _normalise_text(prediction)
        ref_words, pred_words = ref.split(), pred.split()
        word_edits += edit_distance(ref_words, pred_words)
        word_total += len(ref_words)
        char_edits += edit_distance(ref, pred)
        char_total += len(ref)
    return {
        "wer": word_edits / max(word_total, 1),
        "cer": char_edits / max(char_total, 1),
        "word_edits": word_edits,
        "reference_words": word_total,
        "character_edits": char_edits,
        "reference_characters": char_total,
    }


def _span_counter(spans):
    return Counter(
        (int(item["start"]), int(item["end"]), str(item["label"]).casefold())
        for item in spans
    )


def span_detection_metrics(pairs):
    """Compute exact span-and-label precision, recall and F1."""
    true_positive = false_positive = false_negative = 0
    for reference, prediction in pairs:
        expected, actual = _span_counter(reference), _span_counter(prediction)
        overlap = expected & actual
        true_positive += sum(overlap.values())
        false_positive += sum((actual - expected).values())
        false_negative += sum((expected - actual).values())
    precision = true_positive / max(true_positive + false_positive, 1)
    recall = true_positive / max(true_positive + false_negative, 1)
    f1 = 2 * precision * recall / max(precision + recall, 1e-12)
    return {
        "precision": precision,
        "recall": recall,
        "f1": f1,
        "true_positive": true_positive,
        "false_positive": false_positive,
        "false_negative": false_negative,
    }


def field_extraction_metrics(pairs):
    """Compare extracted fields exactly; no fuzzy matching is applied."""
    correct = missing = incorrect = unexpected = total = 0
    for reference, prediction in pairs:
        for key, expected in reference.items():
            total += 1
            if key not in prediction:
                missing += 1
            elif prediction[key] == expected:
                correct += 1
            else:
                incorrect += 1
        unexpected += len(set(prediction) - set(reference))
    return {
        "exact_accuracy": correct / max(total, 1),
        "correct": correct,
        "missing": missing,
        "incorrect": incorrect,
        "unexpected": unexpected,
        "reference_fields": total,
    }


def privacy_leakage_metrics(records):
    """Count supplied prohibited strings found in output text.

    Values are never copied into the returned report. This is a direct-string
    check only; it cannot detect contextual or semantic re-identification.
    """
    checks = leaks = 0
    for record in records:
        prohibited = [str(v).casefold() for v in record.get("privacy", {}).get("prohibited_values", []) if str(v)]
        outputs = [str(v).casefold() for v in record.get("privacy", {}).get("outputs", [])]
        for output in outputs:
            for value in prohibited:
                checks += 1
                if value in output:
                    leaks += 1
    return {
        "checks": checks,
        "direct_string_leaks": leaks,
        "observed_leak_rate": leaks / max(checks, 1),
        "scope": "Exact substring checks against supplied synthetic prohibited values only.",
    }


def human_review_metrics(records):
    """Aggregate optional human rubric scores (integer 1–5) by criterion."""
    values = defaultdict(list)
    for record in records:
        for criterion, score in record.get("human_review", {}).items():
            if isinstance(score, bool) or not isinstance(score, (int, float)) or not 1 <= score <= 5:
                raise ValueError("Human review scores must be numeric values from 1 to 5.")
            values[str(criterion)].append(float(score))
    return {
        criterion: {"mean": sum(scores) / len(scores), "n": len(scores)}
        for criterion, scores in sorted(values.items())
    }
