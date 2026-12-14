#!/usr/bin/env python3
"""Verify the Czech full-text PDF and standalone LaTeX export."""
from __future__ import annotations

import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "build"
PDF = BUILD / "DIO-MF-v0.1.0-Czech-Full-Text.pdf"
TEX = BUILD / "DIO-MF-v0.1.0-Czech-Full-Text.tex"


def command(*args: str) -> str:
    return subprocess.run(args, check=True, capture_output=True, text=True).stdout


def main() -> None:
    for path in (
        BUILD / "cs-full-text-source.md",
        BUILD / "cs-full-text.md",
        PDF,
        TEX,
    ):
        if not path.is_file() or path.stat().st_size == 0:
            raise SystemExit(f"Missing Czech publication export: {path}")

    tex = TEX.read_text(encoding="utf-8")
    for required in (
        r"\documentclass",
        r"\begin{document}",
        r"\RaggedRight",
        r"\hyphenpenalty=10000",
        r"\exhyphenpenalty=10000",
    ):
        if required not in tex:
            raise SystemExit(f"Czech LaTeX export is missing {required}")

    preamble = (ROOT / "templates" / "pdf-preamble-cs.tex").read_text(encoding="utf-8")
    if "pdflang={cs}" not in preamble:
        raise SystemExit("Czech PDF metadata must declare pdflang=cs.")

    info = command("pdfinfo", str(PDF))
    expected_title = (
        "Od hodnot metrik ke konfiguracím: vícemetriková metodologie "
        "pro pozorování reprezentací digitální identity v rámci optimalizace digitální identity (DIO)"
    )
    title_match = re.search(r"(?ms)^Title:\s*(.*?)(?=^[A-Za-z][A-Za-z ]*:\s*|\Z)", info)
    actual_title = " ".join(title_match.group(1).split()) if title_match else ""
    if actual_title != expected_title:
        raise SystemExit(f"The Czech PDF title metadata is missing or incorrect: {actual_title!r}")
    if "Author:          Daniel Beránek" not in info and "Daniel Beránek" not in info:
        raise SystemExit("The Czech PDF author metadata is missing.")
    if not any(line.startswith("Pages:") and int(line.split(":", 1)[1].strip()) > 0
               for line in info.splitlines()):
        raise SystemExit("The Czech PDF has no valid page count.")

    fonts = command("pdffonts", str(PDF))
    if "LibertinusSerif" not in fonts:
        raise SystemExit("The Czech PDF does not contain the expected Libertinus Serif font.")

    extracted = command("pdftotext", "-layout", str(PDF), "-")
    pages = [page for page in extracted.split("\f") if page.strip()]
    if len(pages) < 3:
        raise SystemExit("Expected separate Czech abstract, contents, and manuscript pages.")
    if "Abstrakt" not in pages[0] or "Klíčová slova:" not in pages[0]:
        raise SystemExit("The first Czech PDF page must contain the abstract and keywords.")
    if "1. Úvod" in pages[0]:
        raise SystemExit("The Czech manuscript body must not begin on the abstract page.")
    if not any("Obsah" in page for page in pages[1:3]):
        raise SystemExit("The Czech table of contents must follow the abstract page.")

    body_page = next(
        (index for index, page in enumerate(pages)
         if "Digitální entita se jen zřídka" in page),
        None,
    )
    if body_page is None or body_page < 2:
        raise SystemExit("The Czech manuscript body must begin after the contents page.")

    for term in ("SCI", "DE", "GAS", "IC", "LCD", "PPR", "NMC", "ERQ", "CLC", "ABI", "NME", "LCov"):
        if term not in extracted:
            raise SystemExit(f"Missing metric identifier in Czech PDF: {term}")
    if "Poznámka k verzi a reprodukovatelnosti" not in extracted:
        raise SystemExit("The Czech PDF is missing its version and reproducibility note.")

    print(f"Czech PDF verified: {len(pages)} pages; manuscript starts on page {body_page + 1}.")


if __name__ == "__main__":
    main()
