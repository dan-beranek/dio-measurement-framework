#!/usr/bin/env python3
"""Validate a generated scholarly PDF against its publication metadata bundle."""

from __future__ import annotations

import argparse
import json
import re
import subprocess
from pathlib import Path
from typing import Any


def run_text(args: list[str]) -> str:
    result = subprocess.run(args, check=True, capture_output=True, text=True)
    return result.stdout


def normalize(value: str) -> str:
    return re.sub(r"\s+", " ", value).strip()


def parse_pdfinfo(value: str) -> dict[str, str]:
    fields: dict[str, str] = {}
    for line in value.splitlines():
        match = re.match(r"^([^:]+):\s*(.*?)\s*$", line)
        if match:
            fields[match.group(1).strip()] = normalize(match.group(2))
    return fields


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def validate(bundle: dict[str, Any], pdf_path: Path, tex_path: Path) -> dict[str, Any]:
    require(pdf_path.is_file() and pdf_path.stat().st_size > 0, f"PDF is missing or empty: {pdf_path}")
    require(tex_path.is_file() and tex_path.stat().st_size > 0, f"LaTeX export is missing or empty: {tex_path}")

    authors = bundle.get("authors") or []
    expected_author = "; ".join(str(author["name"]) for author in authors)
    expected_title = normalize(str(bundle["title"]))
    info = parse_pdfinfo(run_text(["pdfinfo", str(pdf_path)]))
    require(normalize(info.get("Title", "")) == expected_title, "PDF title metadata differs from the publication manifest.")
    require(normalize(info.get("Author", "")) == normalize(expected_author), "PDF author metadata differs from the publication manifest.")

    minimum_pages = int((bundle.get("pdf_validation") or {}).get("minimum_pages", 3))
    page_count = int(info.get("Pages", "0"))
    require(page_count >= minimum_pages, f"PDF has {page_count} pages; at least {minimum_pages} are required.")

    font_report = run_text(["pdffonts", str(pdf_path)])
    for font in (bundle.get("pdf_validation") or {}).get("required_fonts", ["LibertinusSerif"]):
        require(str(font) in font_report, f"Required embedded PDF font is missing: {font}")

    extracted = run_text(["pdftotext", "-layout", str(pdf_path), "-"])
    pages = [normalize(page) for page in extracted.split("\f") if page.strip()]
    require(len(pages) >= 3, "PDF text extraction must expose the abstract, contents, and manuscript body.")
    full_text = normalize(" ".join(pages))
    validation = bundle.get("pdf_validation") or {}

    if validation.get("require_abstract_page", True):
        require("Abstract" in pages[0], "The first PDF page must contain the abstract.")
        for author in authors:
            affiliation = normalize(str(author.get("affiliation") or ""))
            require(bool(affiliation), "Publication author is missing an affiliation in the metadata bundle.")
            require(
                affiliation in pages[0],
                f"Author affiliation is missing from the first PDF page: {affiliation}",
            )
        require("Keywords:" in pages[0], "The first PDF page must contain the keywords.")
        for keyword in bundle.get("keywords", []):
            require(str(keyword) in pages[0], f"Keyword missing from the first PDF page: {keyword}")

    if validation.get("require_contents_page", True):
        require(len(pages) > 1 and "Contents" in pages[1], "The table of contents must begin on the second PDF page.")

    body_marker = validation.get("body_start_marker")
    if body_marker:
        marker = normalize(str(body_marker))
        body_page = next((index for index, page in enumerate(pages) if marker in page), None)
        require(body_page is not None, f"PDF body marker is missing: {body_marker}")
        require(body_page >= 2, "The manuscript body must begin after the contents page.")

    for term in validation.get("required_terms", []):
        require(normalize(str(term)) in full_text, f"Required manuscript term is missing from the PDF: {term}")

    for section in validation.get("required_sections", []):
        require(normalize(str(section)) in full_text, f"Required manuscript section is missing from the PDF: {section}")

    for group in validation.get("same_page_groups", []):
        terms = [normalize(str(term)) for term in group]
        require(
            any(all(term in page for term in terms) for page in pages),
            f"These terms must remain on the same PDF page: {terms}",
        )

    tex = tex_path.read_text(encoding="utf-8")
    for marker in (r"\documentclass", r"\begin{document}", r"\tableofcontents", r"\RaggedRight"):
        require(marker in tex, f"LaTeX export is missing required structure: {marker}")
    require(r"\fancyhead" not in tex, "Unexpected running header found in the LaTeX preamble.")

    minimum_equations = int(validation.get("minimum_equations", 0))
    equation_count = tex.count(r"\[")
    require(
        equation_count >= minimum_equations,
        f"LaTeX export contains {equation_count} display equations; at least {minimum_equations} are required.",
    )

    return {
        "publication_id": bundle.get("publication_id"),
        "version": bundle.get("version"),
        "pdf": str(pdf_path),
        "pages": page_count,
        "authors": len(authors),
        "keywords": len(bundle.get("keywords", [])),
        "equations": equation_count,
        "required_terms": len(validation.get("required_terms", [])),
        "required_sections": len(validation.get("required_sections", [])),
        "status": "verified",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bundle", type=Path, required=True)
    parser.add_argument("--pdf", type=Path, required=True)
    parser.add_argument("--latex", type=Path, required=True)
    args = parser.parse_args()
    bundle = json.loads(args.bundle.read_text(encoding="utf-8"))
    report = validate(bundle, args.pdf, args.latex)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
