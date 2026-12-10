"""Render the v0.1 synthetic text corpus as deterministic page-image fixtures.

Images are generated locally at experiment time; no binary scans are committed.
"""
import json
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CORPUS = ROOT / "evaluation/datasets/synthetic-kenyan-legal-seed-v0.1/synthetic-legal-documents.jsonl"


def _font_path():
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/dejavu/DejaVuSans.ttf",
        "/Library/Fonts/Arial.ttf",
        "C:/Windows/Fonts/arial.ttf",
    ]
    for candidate in candidates:
        if Path(candidate).exists():
            return candidate
    raise RuntimeError("A TrueType font is required (CI installs fonts-dejavu-core).")


def _wrap(text, font, max_width, draw):
    words = text.split()
    lines, current = [], ""
    for word in words:
        candidate = f"{current} {word}".strip()
        if current and draw.textbbox((0, 0), candidate, font=font)[2] > max_width:
            lines.append(current)
            current = word
        else:
            current = candidate
    if current:
        lines.append(current)
    return lines


def render_record(record, output_path):
    """Render source_text only, preserving exact text and deterministic variation."""
    width, height = 1654, 2339
    margin = 150
    image = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(image)
    font = ImageFont.truetype(_font_path(), 31)
    y = margin
    line_height = 52
    for paragraph in record["source_text"].splitlines() or [record["source_text"]]:
        for line in _wrap(paragraph, font, width - 2 * margin, draw):
            if y + line_height > height - margin:
                raise ValueError(f"{record['document_id']} does not fit on one page")
            draw.text((margin, y), line, fill="#171717", font=font)
            y += line_height
        y += 24
    # Small deterministic skew/softening simulates a modestly imperfect scan.
    seed = int(record["document_id"].rsplit("-", 1)[-1])
    angle = ((seed % 5) - 2) * 0.25
    image = image.rotate(angle, resample=Image.Resampling.BICUBIC, expand=False, fillcolor="white")
    if seed % 3 == 0:
        image = image.filter(ImageFilter.GaussianBlur(radius=0.25))
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    image.save(output_path, format="PNG", dpi=(200, 200))
    return output_path


def load_corpus(path=DEFAULT_CORPUS):
    with Path(path).open(encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def generate_scans(corpus_path, output_dir):
    records = load_corpus(corpus_path)
    output_dir = Path(output_dir)
    paths = {}
    for record in records:
        paths[record["document_id"]] = str(
            render_record(record, output_dir / f"{record['document_id']}.png")
        )
    return records, paths
