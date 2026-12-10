"""Run a reproducible Tesseract OCR baseline on generated synthetic page images.

This experiment measures OCR text only. It does not perform entity recognition,
structured extraction, pseudonymisation, legal analysis, or production AI work.
"""
import argparse
import json
import shutil
import subprocess
from pathlib import Path

from haki_eval.metrics import text_error_metrics
from tools.generate_synthetic_scans import DEFAULT_CORPUS, generate_scans


def _tesseract_version():
    result = subprocess.run(["tesseract", "--version"], check=True, capture_output=True, text=True)
    return result.stdout.splitlines()[0].strip()


def _available_languages():
    result = subprocess.run(["tesseract", "--list-langs"], check=True, capture_output=True, text=True)
    return {line.strip() for line in result.stdout.splitlines()[1:] if line.strip()}


def run_baseline(corpus_path, output_dir, required_languages=("eng", "swa")):
    if not shutil.which("tesseract"):
        raise RuntimeError("Tesseract is not installed.")
    available = _available_languages()
    missing = sorted(set(required_languages) - available)
    if missing:
        raise RuntimeError("Missing Tesseract language data: " + ", ".join(missing))

    output_dir = Path(output_dir)
    image_dir = output_dir / "scans"
    records, images = generate_scans(corpus_path, image_dir)
    predictions = []
    by_language = {}
    for record in records:
        language = record["language"]
        tess_lang = "eng" if language == "en" else "swa"
        result = subprocess.run(
            ["tesseract", images[record["document_id"]], "stdout", "-l", tess_lang, "--psm", "6"],
            check=True, capture_output=True, text=True,
        )
        text = result.stdout.strip()
        predictions.append({
            "document_id": record["document_id"],
            "ocr_text": text,
            "entities": [],
            "fields": {},
        })
        by_language.setdefault(language, []).append((record["source_text"], text))

    output_dir.mkdir(parents=True, exist_ok=True)
    prediction_path = output_dir / "predictions.jsonl"
    prediction_path.write_text(
        "".join(json.dumps(item, ensure_ascii=False) + "\n" for item in predictions),
        encoding="utf-8",
    )
    summary = {
        "experiment": "HAKI-EVAL synthetic OCR baseline v0.1",
        "engine": _tesseract_version(),
        "configuration": {"page_segmentation_mode": 6, "dpi": 200, "preprocessing": "deterministic mild skew; selected pages receive light Gaussian blur"},
        "corpus": str(corpus_path),
        "records": len(records),
        "images_generated": len(images),
        "language_results": {
            language: {
                "records": len(pairs),
                **text_error_metrics(pairs),
            }
            for language, pairs in sorted(by_language.items())
        },
        "prediction_file": str(prediction_path),
        "scope": "OCR text extraction only. Entity and structured-field predictions are intentionally empty; this is not an information-extraction or HAKI production result.",
        "reference_limitation": "The corpus reference annotations have not undergone independent semantic review. OCR text is compared with the exact synthetic source_text, not with real scanned legal documents.",
    }
    report_path = output_dir / "baseline-report.json"
    report_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--corpus", default=str(DEFAULT_CORPUS))
    parser.add_argument("--output-dir", default="artifacts/haki-eval-ocr-baseline")
    parser.add_argument("--require-languages", nargs="+", default=["eng", "swa"])
    args = parser.parse_args()
    print(json.dumps(run_baseline(args.corpus, args.output_dir, tuple(args.require_languages)), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
