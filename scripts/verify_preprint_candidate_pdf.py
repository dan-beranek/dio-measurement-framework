#!/usr/bin/env python3
"""Verify the rendered English and Czech DIO-MF 0.1.1 candidate PDFs."""
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "data" / "publication-candidate-v0.1.1.json"
BUILD = ROOT / "build" / "v0.1.1-candidate"


def command(*args: str) -> str:
    return subprocess.run(args, check=True, text=True, capture_output=True).stdout


def normalized_pdf_text(path: Path) -> tuple[str, list[str]]:
    raw = command("pdftotext", "-layout", str(path), "-")
    pages = [page for page in raw.split("\f") if page.strip()]
    return re.sub(r"\s+", " ", raw).casefold(), pages


def verify_one(path: Path, expected_title: str, keywords: list[str], final_heading: str, previous_heading: str) -> dict:
    if not path.is_file() or path.stat().st_size == 0:
        raise ValueError(f"PDF is missing or empty: {path}")
    info = command("pdfinfo", str(path))
    if not re.search(r"(?m)^Pages:\s+[1-9]\d*$", info):
        raise ValueError(f"PDF page count is invalid: {path.name}")
    if not re.search(r"(?m)^Author:\s+Daniel Beránek\s*$", info):
        raise ValueError(f"PDF author metadata is missing: {path.name}")
    title = re.search(r"(?m)^Title:\s*(.+)$", info)
    if not title or " ".join(title.group(1).split()) != expected_title:
        raise ValueError(f"PDF title metadata does not match the candidate: {path.name}")
    if not re.search(r"(?m)^Keywords:\s*.+$", info):
        raise ValueError(f"PDF keywords metadata is missing: {path.name}")

    text, pages = normalized_pdf_text(path)
    for item in ("independent researcher, brno, czech republic", "dan@danielberanek.cz", final_heading.casefold()):
        if item.casefold() not in text:
            raise ValueError(f"PDF text is missing {item!r}: {path.name}")
    missing = [term for term in keywords if term.casefold() not in text]
    if missing:
        raise ValueError(f"PDF is missing keyword terms: {missing}")
    if len(pages) < 3:
        raise ValueError("Expected separate abstract, contents and manuscript pages.")
    if "abstract" not in pages[0].casefold() or "keywords:" not in pages[0].casefold():
        raise ValueError("The first page must contain the abstract and keyword paragraph.")
    if "contents" not in pages[1].casefold():
        raise ValueError("The table of contents must begin on the second page.")
    if text.find(final_heading.casefold()) < text.find(previous_heading.casefold()):
        raise ValueError("AI disclosure must follow the version/reproducibility note.")
    return {"file": path.name, "bytes": path.stat().st_size, "pages": len(pages)}


def main() -> int:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    title = manifest["title"]
    full = manifest["full_text"]
    results = [
        verify_one(
            BUILD / full["pdf_artifact"],
            title,
            manifest["keyword_profile"]["resolved_keywords"],
            manifest["ai_disclosure"]["full_text_heading"],
            "Version and reproducibility note",
        ),
        verify_one(
            BUILD / full["pdf_artifact_cs"],
            "Od hodnot metrik ke konfiguracím: vícemetriková metodologie pro pozorování reprezentací digitální identity v rámci optimalizace digitální identity (DIO)",
            manifest["keyword_profile"]["czech_keyword_projection"],
            manifest["ai_disclosure"]["full_text_heading_cs"],
            "Poznámka k verzi a reprodukovatelnosti",
        ),
    ]
    print(json.dumps({"status": "PASS", "pdfs": results}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
