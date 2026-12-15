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


def verify_one(
    path: Path,
    expected_title: str,
    keywords: list[str],
    final_heading: str,
    previous_heading: str,
    abstract_marker: str,
    keyword_marker: str,
    contents_marker: str,
    body_marker: str,
) -> dict:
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
    keyword_metadata = re.search(r"(?m)^Keywords:\s*(.+)$", info)
    if not keyword_metadata:
        raise ValueError(f"PDF keywords metadata is missing: {path.name}")
    metadata_text = keyword_metadata.group(1).casefold()
    missing_metadata = [term for term in keywords if term.casefold() not in metadata_text]
    if missing_metadata:
        raise ValueError(f"PDF metadata is missing keyword terms: {missing_metadata}")

    text, pages = normalized_pdf_text(path)
    for item in ("independent researcher, brno, czech republic", "dan@danielberanek.cz", final_heading.casefold()):
        if item.casefold() not in text:
            raise ValueError(f"PDF text is missing {item!r}: {path.name}")
    missing = [term for term in keywords if term.casefold() not in text]
    if missing:
        raise ValueError(f"PDF is missing keyword terms: {missing}")
    if len(pages) < 3:
        raise ValueError("Expected separate front matter, contents and manuscript pages.")
    normalized_pages = [re.sub(r"\\s+", " ", page).casefold() for page in pages]
    abstract_page = next(
        (index for index, page in enumerate(normalized_pages) if abstract_marker.casefold() in page),
        None,
    )
    keyword_page = next(
        (index for index, page in enumerate(normalized_pages) if keyword_marker.casefold() in page),
        None,
    )
    contents_page = next(
        (
            index for index, page in enumerate(normalized_pages)
            if contents_marker.casefold() in page
            and index > (keyword_page if keyword_page is not None else -1)
        ),
        None,
    )
    body_page = next(
        (index for index, page in enumerate(normalized_pages) if body_marker.casefold() in page),
        None,
    )
    if abstract_page is None or keyword_page is None or contents_page is None or body_page is None:
        preview = "\\n---PAGE BREAK---\\n".join(pages[:4])
        raise ValueError(
            "Could not locate Abstract, complete Keywords, Contents and manuscript body in the expected order. "
            f"First pages:\\n{preview[:5000]}"
        )
    if not (abstract_page <= keyword_page < contents_page < body_page):
        raise ValueError(
            f"Unexpected front-matter order: abstract={abstract_page + 1}, "
            f"keywords={keyword_page + 1}, contents={contents_page + 1}, body={body_page + 1}."
        )
    preface = " ".join(normalized_pages[:contents_page])
    missing_frontmatter = [term for term in keywords if term.casefold() not in preface]
    if missing_frontmatter:
        raise ValueError(f"Keywords missing before the contents page: {missing_frontmatter}")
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
            "abstract",
            "keywords:",
            "contents",
            "a digital entity rarely appears",
        ),
        verify_one(
            BUILD / full["pdf_artifact_cs"],
            "Od hodnot metrik ke konfiguracím: vícemetriková metodologie pro pozorování reprezentací digitální identity v rámci optimalizace digitální identity (DIO)",
            manifest["keyword_profile"]["czech_keyword_projection"],
            manifest["ai_disclosure"]["full_text_heading_cs"],
            "Poznámka k verzi a reprodukovatelnosti",
            "abstrakt",
            "klíčová slova:",
            "obsah",
            "digitální entita se jen zřídka vyskytuje",
        ),
    ]
    print(json.dumps({"status": "PASS", "pdfs": results}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
