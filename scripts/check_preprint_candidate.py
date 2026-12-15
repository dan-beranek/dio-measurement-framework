#!/usr/bin/env python3
"""Validate the unreleased DIO-MF 0.1.1 manuscript and its deposit metadata."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MANIFEST = ROOT / "data" / "publication-candidate-v0.1.1.json"


def keyword_line(markdown: str, label: str) -> list[str]:
    match = re.search(rf"(?m)^\*\*{re.escape(label)}:\*\*\s*(.+)$", markdown)
    if not match:
        raise ValueError(f"Missing {label} line.")
    return [item.strip() for item in match.group(1).split(";") if item.strip()]


def final_section(markdown: str, heading: str) -> str:
    marker = f"## {heading}"
    index = markdown.rfind(marker)
    if index < 0:
        raise ValueError(f"Missing final section: {heading}")
    section = markdown[index:].strip()
    if not section.startswith(marker) or markdown[index + len(marker):].strip() == "":
        raise ValueError(f"Section is empty: {heading}")
    if re.search(r"(?m)^#{1,2}\s+", markdown[index + len(marker):]):
        raise ValueError(f"{heading} is not the final manuscript section.")
    return section


def validate(manifest_path: Path, keyword_registry_path: Path) -> dict:
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    registry = json.loads(keyword_registry_path.read_text(encoding="utf-8"))

    if manifest.get("version") != "0.1.1":
        raise ValueError("Candidate manifest must describe version 0.1.1.")
    if manifest.get("release_status") != "release_candidate":
        raise ValueError("Candidate must remain in release_candidate status.")
    if manifest.get("document_status") != "ready_for_review":
        raise ValueError("Candidate must remain ready_for_review.")
    if manifest.get("published_at") is not None:
        raise ValueError("Unreleased candidate must not have a publication date.")
    if manifest.get("doi", {}).get("version") is not None:
        raise ValueError("Unreleased candidate must not contain a publication DOI.")
    if manifest.get("archive", {}).get("enabled") is not False:
        raise ValueError("Zenodo deposit must remain disabled for this candidate.")
    if manifest.get("publication_decision", {}).get("publish_authorized") is not False:
        raise ValueError("Candidate publication must not be authorized.")
    if manifest.get("publication_decision", {}).get("web_publication_authorized") is not False:
        raise ValueError("Candidate web publication must not be authorized.")

    author = manifest.get("author", {})
    expected_affiliation = "Independent Researcher, Brno, Czech Republic"
    if author.get("name") != "Daniel Beránek":
        raise ValueError("Unexpected author name.")
    if author.get("affiliation") != expected_affiliation:
        raise ValueError("Author affiliation is missing or inconsistent.")
    if author.get("email") != "dan@danielberanek.cz":
        raise ValueError("Author contact email is missing or inconsistent.")
    if author.get("orcid") != "0009-0004-0050-0264":
        raise ValueError("Author ORCID is missing or inconsistent.")

    keyword_config = manifest.get("keyword_profile", {})
    profile_id = keyword_config.get("profile_id")
    if profile_id != "dio-mf-preprint":
        raise ValueError("Unexpected canonical keyword profile.")
    if registry.get("registry_version") != keyword_config.get("registry_version"):
        raise ValueError(
            "Keyword registry version changed; refresh the candidate snapshot and manuscript."
        )
    profile = registry.get("work_profiles", {}).get(profile_id)
    if not profile:
        raise ValueError(f"Canonical profile not found: {profile_id}")
    canonical = profile.get("resolved_keywords", [])
    snapshot = keyword_config.get("resolved_keywords", [])
    if canonical != snapshot:
        raise ValueError("Candidate keyword snapshot differs from the canonical resolved sequence.")
    if len(canonical) != 19 or keyword_config.get("resolved_keyword_count") != 19:
        raise ValueError(f"Expected 19 canonical keywords; found {len(canonical)}.")
    if len({item.casefold() for item in canonical}) != len(canonical):
        raise ValueError("Canonical keyword profile contains case-insensitive duplicates.")

    full_text = manifest["full_text"]
    en_path = ROOT / full_text["source"]
    cs_path = ROOT / full_text["source_cs"]
    if not en_path.is_file() or not cs_path.is_file():
        raise ValueError("One or both version 0.1.1 manuscripts are missing.")
    en = en_path.read_text(encoding="utf-8")
    cs = cs_path.read_text(encoding="utf-8")

    expected_header = [
        "**Daniel Beránek**",
        expected_affiliation,
        "[dan@danielberanek.cz](mailto:dan@danielberanek.cz)",
        "[0009-0004-0050-0264](https://orcid.org/0009-0004-0050-0264)",
    ]
    first_block = en.split("---", 1)[0]
    for value in expected_header:
        if value not in first_block:
            raise ValueError(f"English manuscript header is missing: {value}")
    for value in expected_header[:3]:
        if value not in cs.split("---", 1)[0]:
            raise ValueError(f"Czech manuscript header is missing: {value}")

    if keyword_line(en, "Keywords") != canonical:
        raise ValueError("English paper Keywords are not the complete canonical 19-term sequence.")
    cs_projection = keyword_config.get("czech_keyword_projection", [])
    if len(cs_projection) != len(canonical):
        raise ValueError("Czech keyword projection must have 19 entries in the same order.")
    if keyword_line(cs, "Klíčová slova") != cs_projection:
        raise ValueError("Czech paper keywords do not match the declared 19-term projection.")

    ai = manifest.get("ai_disclosure", {})
    zenodo_note = ai.get("zenodo_additional_note", {})
    if (zenodo_note.get("legacy_api_mapping") != "metadata.notes" or zenodo_note.get("ui_field") != "Additional description" or zenodo_note.get("description_type") != "Notes" or zenodo_note.get("outside_description") is not True):
        raise ValueError("Zenodo AI note must map to the separate metadata.notes field.")
    if not zenodo_note.get("content") or zenodo_note.get("language") != "English":
        raise ValueError("Zenodo AI note or its language declaration is missing.")
    en_ai = final_section(en, ai["full_text_heading"])
    final_section(cs, ai["full_text_heading_cs"])
    if len(zenodo_note["content"].split()) >= len(en_ai.split()):
        raise ValueError("Zenodo note must be shorter than the full manuscript disclosure.")
    if "{zenodo_doi_url}" not in ai.get("secondary_platform_note_template", ""):
        raise ValueError("Secondary platform note must resolve to the canonical Zenodo DOI after publication.")

    if "**Publication:** DIO-MF version 0.1.1" not in first_block:
        raise ValueError("English manuscript version identification is inconsistent.")
    if "Published:" in first_block or "Publikováno:" in cs.split("---", 1)[0]:
        raise ValueError("Unreleased candidate must not claim a publication date.")

    return {
        "version": manifest["version"],
        "keywords": len(canonical),
        "ai_words": len(en_ai.split()),
        "zenodo_note_words": len(zenodo_note["content"].split()),
        "affiliation": author["affiliation"],
        "manuscript_en": str(en_path.relative_to(ROOT)),
        "manuscript_cs": str(cs_path.relative_to(ROOT)),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument("--keyword-registry", type=Path, required=True)
    parser.add_argument("--write-build-inputs", action="store_true")
    args = parser.parse_args()
    result = validate(args.manifest.resolve(), args.keyword_registry.resolve())
    if args.write_build_inputs:
        sys.path.insert(0, str(ROOT / "scripts"))
        from markdown_to_html import normalize_full_text_markdown

        manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
        out_dir = ROOT / "build" / "v0.1.1-candidate"
        out_dir.mkdir(parents=True, exist_ok=True)
        for key, output in (
            ("source", "full-text.md"),
            ("source_cs", "cs-full-text.md"),
        ):
            source = ROOT / manifest["full_text"][key]
            text = source.read_text(encoding="utf-8")
            (out_dir / output.replace(".md", "-source.md")).write_text(text, encoding="utf-8")
            (out_dir / output).write_text(normalize_full_text_markdown(text), encoding="utf-8")
    print(json.dumps({"status": "PASS", **result}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
