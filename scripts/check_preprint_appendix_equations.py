#!/usr/bin/env python3
"""Verify Appendix A fidelity and the generated HTML/Markdown math export paths."""
from __future__ import annotations

import html
import json
import shutil
import subprocess
from pathlib import Path

from markdown_to_html import normalize_full_text_markdown

ROOT = Path(__file__).resolve().parents[1]
PUBLICATION_MANIFEST = ROOT / "data" / "publication.json"

def registered_manuscript_path() -> Path:
    publication = json.loads(PUBLICATION_MANIFEST.read_text(encoding="utf-8"))
    return ROOT / publication["full_text"]["source"]
METRICS_DIR = ROOT / "data" / "metrics"
PREVIEW_HTML = ROOT / "build" / "previews" / "publications" / "dio-measurement-framework" / "0.1.0" / "index.html"
PAPER_MARKDOWN = ROOT / "build" / "paper.md"
FULL_TEXT_SOURCE_MARKDOWN = ROOT / "build" / "full-text-source.md"
FULL_TEXT_MARKDOWN = ROOT / "build" / "full-text.md"
FULL_TEXT_HTML = ROOT / "build" / "site" / "publications" / "dio-measurement-framework" / "0.1.0" / "full-text" / "index.html"
PDF_WORKFLOW = ROOT / ".github" / "workflows" / "build-preprint.yml"

def canonical_equations() -> dict[str, str]:
    result: dict[str, str] = {}
    for path in sorted(METRICS_DIR.glob("*.json")):
        record = json.loads(path.read_text(encoding="utf-8"))
        metric_id = record["id"]
        latex = record["equation"]["latex"]
        if metric_id in result:
            raise AssertionError(f"Duplicate canonical metric ID: {metric_id}")
        result[metric_id] = latex if latex is not None else "null"
    if len(result) != 12:
        raise AssertionError(f"Expected 12 canonical metric records; found {len(result)}")
    return result

def appendix_equations(text: str) -> dict[str, str]:
    try:
        appendix = text.split("## Appendix A. Canonical metric equation strings", 1)[1]
        appendix = appendix.split("## Version and reproducibility note", 1)[0]
    except IndexError as exc:
        raise AssertionError("Appendix A or Revision note heading is missing.") from exc
    lines = appendix.splitlines()
    result: dict[str, str] = {}
    for index, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith("**") and stripped.endswith(":**") and stripped.count("**") == 2:
            metric_id = stripped[2:-3]
            if metric_id in result:
                raise AssertionError(f"Duplicate equation entry in Appendix A: {metric_id}")
            opening_index = index + 1
            while opening_index < len(lines) and not lines[opening_index].strip():
                opening_index += 1
            if (
                opening_index + 2 >= len(lines)
                or lines[opening_index].strip() != chr(92) + "["
                or lines[opening_index + 2].strip() != chr(92) + "]"
            ):
                raise AssertionError(f"{metric_id}: expected a display equation block.")
            result[metric_id] = lines[opening_index + 1]
            continue
        if stripped.startswith("**") and ":** `null`" in stripped:
            metric_id = stripped[2:stripped.index(":**")]
            if metric_id in result:
                raise AssertionError(f"Duplicate equation entry in Appendix A: {metric_id}")
            result[metric_id] = "null"
    return result

def verify_export_rendering(equations: dict[str, str]) -> None:
    if (
        not PREVIEW_HTML.is_file()
        or not PAPER_MARKDOWN.is_file()
        or not FULL_TEXT_SOURCE_MARKDOWN.is_file()
        or not FULL_TEXT_MARKDOWN.is_file()
        or not FULL_TEXT_HTML.is_file()
    ):
        raise AssertionError(
            "Generated structured preview, full-text Markdown and full-text HTML must exist; run scripts/build.py first."
        )
    html_output = PREVIEW_HTML.read_text(encoding="utf-8")
    markdown_output = PAPER_MARKDOWN.read_text(encoding="utf-8")
    full_text_source = FULL_TEXT_SOURCE_MARKDOWN.read_text(encoding="utf-8")
    full_text_markdown = FULL_TEXT_MARKDOWN.read_text(encoding="utf-8")
    full_text_html = FULL_TEXT_HTML.read_text(encoding="utf-8")
    manuscript_path = registered_manuscript_path()
    manuscript_source = manuscript_path.read_text(encoding="utf-8")
    if full_text_source != manuscript_source:
        raise AssertionError("build/full-text-source.md must be an exact copy of the registered editorial manuscript source.")
    if full_text_markdown != normalize_full_text_markdown(full_text_source):
        raise AssertionError("build/full-text.md must be the deterministic display-prepared version of the registered manuscript.")
    if "Version and reproducibility note" not in full_text_html:
        raise AssertionError("The published full-text HTML is missing its version and reproducibility note.")
    if full_text_html.count('class="math inline"') < 10:
        raise AssertionError("The published full-text HTML must typeset the inline formulae as MathJax.")
    if "appendix-a-canonical-metric-equation-strings" not in full_text_html:
        raise AssertionError("The published full-text HTML is missing Appendix A.")
    mathjax_script = '<script defer src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>'
    if mathjax_script not in html_output:
        raise AssertionError("Generated publication preview does not load MathJax 3.")
    non_null = {metric_id: latex for metric_id, latex in equations.items() if latex != "null"}
    for metric_id, latex in non_null.items():
        markdown_block = "$$" + chr(10) + latex + chr(10) + "$$"
        if markdown_block not in markdown_output:
            raise AssertionError(f"{metric_id}: generated paper.md does not preserve the canonical display equation.")
        if latex not in full_text_markdown:
            raise AssertionError(f"{metric_id}: full-text Markdown does not preserve the canonical equation source.")
        html_block = '<div class="equation">' + chr(92) + "[" + html.escape(latex, quote=False) + chr(92) + "]</div>"
        if html_block not in html_output:
            raise AssertionError(f"{metric_id}: structured MathJax HTML does not preserve the canonical display equation.")
        if html.escape(latex, quote=False) not in full_text_html:
            raise AssertionError(f"{metric_id}: full-text HTML does not preserve the canonical TeX expression.")
    pandoc = shutil.which("pandoc")
    if not pandoc:
        raise AssertionError("Pandoc is required for the equation-rendering verification step.")
    math_source = (chr(10) + chr(10)).join("$$" + chr(10) + latex + chr(10) + "$$" for latex in non_null.values())
    rendered = subprocess.run(
        [pandoc, "--from=markdown+tex_math_dollars", "--to=html5", "--mathml"],
        input=math_source,
        text=True,
        capture_output=True,
        check=True,
    ).stdout
    math_count = rendered.count("<math ")
    if math_count != len(non_null):
        raise AssertionError(f"Pandoc rendered {math_count} MathML expressions; expected {len(non_null)}.")
    for metric_id, latex in non_null.items():
        if html.escape(latex, quote=False) not in rendered:
            raise AssertionError(f"{metric_id}: Pandoc MathML annotation lost the canonical TeX source.")
    workflow = PDF_WORKFLOW.read_text(encoding="utf-8")
    required_math_extensions = "--from=markdown+tex_math_single_backslash+tex_math_dollars+pipe_tables"
    if required_math_extensions not in workflow or "--pdf-engine=xelatex" not in workflow:
        raise AssertionError("PDF export workflow must parse both single-backslash and dollar-delimited TeX and render with XeLaTeX.")
    dynamic_pdf_output = "-o build/${{ steps.publication.outputs.pdf_filename }}"
    dynamic_latex_output = dynamic_pdf_output + ".tex"
    if dynamic_pdf_output not in workflow or dynamic_latex_output not in workflow:
        raise AssertionError(
            "PDF export workflow must derive both the PDF and standalone LaTeX filenames "
            "from the canonical publication manifest."
        )
    publication = json.loads(PUBLICATION_MANIFEST.read_text(encoding="utf-8"))
    pdf_filename = publication.get("full_text", {}).get("pdf_artifact")
    if not isinstance(pdf_filename, str) or not pdf_filename.lower().endswith(".pdf"):
        raise AssertionError("The canonical publication manifest must identify a PDF artifact.")
    print(
        f"PASS: {len(equations)} Appendix entries match canonical JSON; "
        f"{len(non_null)} equations survive structured Markdown/HTML, full-text Markdown/HTML, Pandoc MathML, and the XeLaTeX PDF workflow."
    )

def main() -> None:
    manuscript = registered_manuscript_path().read_text(encoding="utf-8")
    expected = canonical_equations()
    actual = appendix_equations(manuscript)
    if actual.keys() != expected.keys():
        raise AssertionError(
            f"Appendix metric IDs differ: missing={sorted(expected.keys() - actual.keys())}, "
            f"extra={sorted(actual.keys() - expected.keys())}"
        )
    mismatches = {
        metric_id: {"expected": expected[metric_id], "actual": actual[metric_id]}
        for metric_id in expected
        if expected[metric_id] != actual[metric_id]
    }
    if mismatches:
        raise AssertionError(f"Appendix A differs from canonical equation.latex values: {mismatches}")
    verify_export_rendering(expected)

if __name__ == "__main__":
    main()
