#!/usr/bin/env python3
"""Verify that preprint Appendix A reproduces canonical metric equations verbatim."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANUSCRIPT = ROOT / "publications" / "DIO-MF-Preprint-Draft-0.1.0-Revision-8.md"
METRICS_DIR = ROOT / "data" / "metrics"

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
        appendix = appendix.split("## Revision note", 1)[0]
    except IndexError as exc:
        raise AssertionError("Appendix A or Revision note heading is missing.") from exc
    lines = appendix.splitlines()
    result: dict[str, str] = {}
    for index, line in enumerate(lines):
        heading = re.fullmatch(r"\*\*([A-Za-z]+):\*\*", line.strip())
        if heading:
            metric_id = heading.group(1)
            if metric_id in result:
                raise AssertionError(f"Duplicate equation entry in Appendix A: {metric_id}")
            opening_index = index + 1
            while opening_index < len(lines) and not lines[opening_index].strip():
                opening_index += 1
            if opening_index + 2 >= len(lines) or lines[opening_index].strip() != r"\[" or lines[opening_index + 2].strip() != r"\]":
                raise AssertionError(f"{metric_id}: expected a display equation block.")
            result[metric_id] = lines[opening_index + 1]
            continue
        null_heading = re.fullmatch(r"\*\*([A-Za-z]+):\*\*\s+`null`.*", line.strip())
        if null_heading:
            metric_id = null_heading.group(1)
            if metric_id in result:
                raise AssertionError(f"Duplicate equation entry in Appendix A: {metric_id}")
            result[metric_id] = "null"
    return result

def main() -> None:
    manuscript = MANUSCRIPT.read_text(encoding="utf-8")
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
    print("PASS: Appendix A reproduces all 12 canonical equation.latex values exactly.")

if __name__ == "__main__":
    main()
