#!/usr/bin/env python3
"""Export a validated, manifest-driven metadata bundle for scholarly deposit adapters."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path
from typing import Any


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git_blob_sha(data: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()


def extract_section(markdown: str, heading: str) -> list[str]:
    lines = markdown.splitlines()
    start = None
    pattern = re.compile(r"^##\s+" + re.escape(heading) + r"\s*$", re.IGNORECASE)
    for index, line in enumerate(lines):
        if pattern.match(line.strip()):
            start = index + 1
            break
    if start is None:
        raise ValueError(f"Full-text source has no '## {heading}' section.")
    result = []
    for line in lines[start:]:
        if re.match(r"^#{1,6}\s+", line.strip()):
            break
        if re.fullmatch(r"[-*_]{3,}", line.strip()):
            continue
        if line.strip():
            result.append(line.strip())
    if not result:
        raise ValueError(f"The '{heading}' section is empty.")
    return result


def plain_markdown(value: str) -> str:
    value = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", value)
    value = re.sub(r"[*_]{1,3}", "", value)
    return re.sub(r"\s+", " ", value).strip()


def extract_abstract(markdown: str) -> str:
    paragraphs = extract_section(markdown, "Abstract")
    abstract_paragraphs = [
        paragraph for paragraph in paragraphs
        if not re.match(r"^\*{0,2}Keywords:\*{0,2}\s*", paragraph, re.IGNORECASE)
    ]
    abstract = plain_markdown(" ".join(abstract_paragraphs))
    if len(abstract) < 100:
        raise ValueError("Extracted abstract is unexpectedly short.")
    return abstract


def extract_document_keywords(markdown: str) -> list[str]:
    """Read the manuscript's visible Keywords line for comparison with the registry."""
    matches = [
        line.strip()
        for line in markdown.splitlines()
        if re.match(r"^\s*\*{0,2}Keywords:\*{0,2}\s*", line, re.IGNORECASE)
    ]
    if len(matches) != 1:
        raise ValueError(f"Expected exactly one manuscript Keywords line; found {len(matches)}.")
    match = re.match(r"^\s*\*{0,2}Keywords:\*{0,2}\s*(.*?)\s*$", matches[0], re.IGNORECASE)
    values = [value.strip() for value in (match.group(1) if match else "").split(";")]
    if not values or any(not value for value in values):
        raise ValueError("The manuscript Keywords line is empty or malformed.")
    return values


def extract_references(markdown: str, reference_records: list[dict[str, Any]]) -> list[str]:
    entries = [plain_markdown(line) for line in extract_section(markdown, "References")]
    if len(entries) != len(reference_records):
        raise ValueError(
            f"Bibliography/source registry mismatch: manuscript has {len(entries)} entries, "
            f"references.json has {len(reference_records)}."
        )
    for record in reference_records:
        identifier = record.get("doi") or record.get("url")
        if not identifier:
            raise ValueError(f"Reference {record.get('id')!r} has no DOI or URL.")
        normalized = str(identifier).removeprefix("https://doi.org/")
        if not any(normalized in entry for entry in entries):
            raise ValueError(
                f"Reference {record.get('id')!r} is not represented in the manuscript bibliography."
            )
    return entries


def resolve_keywords(registry: dict[str, Any], profile_id: str) -> list[str]:
    if registry.get("status") != "canonical-approved":
        raise ValueError("The canonical keyword registry is not approved.")
    policy = registry.get("export_policy") or {}
    if policy.get("approved") is not True:
        raise ValueError("The keyword registry export policy is not approved.")
    profile = (registry.get("work_profiles") or {}).get(profile_id)
    if not isinstance(profile, dict):
        raise ValueError(f"Keyword work profile {profile_id!r} does not exist.")
    selectors = profile.get("chunks")
    chunks = registry.get("chunks")
    order = policy.get("chunk_order")
    if not isinstance(selectors, dict) or not isinstance(chunks, dict) or not isinstance(order, list):
        raise ValueError("Keyword registry profile or chunk definitions are malformed.")
    if set(selectors) != set(order):
        raise ValueError("Keyword profile selectors do not cover the canonical C0-C6 order.")
    if selectors.get("C0_identity_invariant") != "all":
        raise ValueError("The complete C0 identity invariant is mandatory.")
    c1 = selectors.get("C1_reconstruction_environments")
    if not isinstance(c1, list):
        raise ValueError("C1 must be an explicit ordered selection.")
    if c1 == ["all"]:
        raise ValueError("C1 cannot use the all selector.")
    resolved: list[str] = []
    seen: set[str] = set()
    for chunk_name in order:
        definition = chunks.get(chunk_name)
        if not isinstance(definition, dict) or not isinstance(definition.get("terms"), list):
            raise ValueError(f"Canonical keyword chunk {chunk_name!r} is missing.")
        terms = definition["terms"]
        selector = selectors[chunk_name]
        if selector == "all":
            selected = list(terms)
        elif selector == "none":
            selected = []
        elif isinstance(selector, list):
            selected = selector
            if any(not isinstance(term, str) or not term.strip() for term in selected):
                raise ValueError(f"Invalid term in keyword selector {chunk_name!r}.")
            if chunk_name == "C1_reconstruction_environments":
                positions = [terms.index(term) if term in terms else -1 for term in selected]
                if -1 in positions or positions != sorted(positions) or len(set(selected)) != len(selected):
                    raise ValueError("C1 terms must be known global candidates in canonical order.")
            elif chunk_name != "C2_work_positioning":
                positions = [terms.index(term) if term in terms else -1 for term in selected]
                if -1 in positions or positions != sorted(positions) or len(set(selected)) != len(selected):
                    raise ValueError(f"{chunk_name} terms violate canonical membership or order.")
        else:
            raise ValueError(f"Invalid selector for keyword chunk {chunk_name!r}.")
        for term in selected:
            folded = term.casefold()
            if folded not in seen:
                seen.add(folded)
                resolved.append(term)
    declared = profile.get("resolved_keywords")
    if resolved != declared:
        raise ValueError("Resolved keyword sequence does not match the canonical flattened profile.")
    if not resolved or len(resolved) != len(set(term.casefold() for term in resolved)):
        raise ValueError("Resolved keyword sequence is empty or contains duplicates.")
    return resolved


def build_bundle(
    manifest: dict[str, Any],
    references_data: list[dict[str, Any]],
    full_text: str,
    registry: dict[str, Any],
    keyword_snapshot: dict[str, Any],
    registry_bytes: bytes,
    rights_review: dict[str, Any],
    deposit_provider: str,
) -> dict[str, Any]:
    publisher = manifest.get("publisher_metadata") or {}
    profile_id = publisher.get("keyword_profile_id")
    if not profile_id:
        raise ValueError("publication.json must declare publisher_metadata.keyword_profile_id.")
    source = keyword_snapshot.get("source") or {}
    expected_source = {
        "registry_version": registry.get("registry_version"),
        "source_sha256": sha256(registry_bytes),
        "source_blob_sha": git_blob_sha(registry_bytes),
    }
    for key, actual in expected_source.items():
        if source.get(key) != actual:
            raise ValueError(f"Pinned keyword snapshot mismatch for {key}.")
    if source.get("registry_status") != "canonical-approved":
        raise ValueError("Pinned keyword registry status is not canonical-approved.")
    if registry.get("status") != source.get("registry_status"):
        raise ValueError("Keyword registry status differs from the pinned web snapshot.")
    keywords = resolve_keywords(registry, str(profile_id))
    manuscript_keywords = extract_document_keywords(full_text)
    if manuscript_keywords != keywords:
        raise ValueError(
            "The manuscript Keywords line differs from the canonical work-profile sequence. "
            "Update the manuscript revision or the approved registry profile."
        )
    references = extract_references(full_text, references_data)
    abstract = extract_abstract(full_text)
    authors = manifest.get("authors")
    if not authors:
        author = manifest.get("author") or {}
        authors = [{
            "name": author.get("name"),
            "orcid": author.get("orcid"),
            "citation_name": author.get("citation_name"),
            "affiliation": author.get("affiliation"),
        }]
    if not isinstance(authors, list) or not authors:
        raise ValueError("Publication manifest must define at least one author.")
    for author in authors:
        if (
            not isinstance(author, dict)
            or not author.get("name")
            or not author.get("orcid")
            or not author.get("citation_name")
            or not author.get("affiliation")
        ):
            raise ValueError("Every publisher author needs a display name, citation name, ORCID, and affiliation.")
    license_data = manifest.get("license") or {}
    if not license_data.get("identifier") or not license_data.get("url"):
        raise ValueError("Publication manifest has no complete scholarly license.")
    rights_targets = publisher.get("rights_review_targets") or {}
    rights_target_id = rights_targets.get(deposit_provider)
    if not rights_target_id:
        raise ValueError(
            f"Publication manifest has no Rights Review target for deposit provider {deposit_provider!r}."
        )
    targets = rights_review.get("targets") or []
    rights_target = next(
        (item for item in targets if item.get("id") == rights_target_id),
        None,
    )
    if rights_target is None:
        raise ValueError(
            f"Rights Review target {rights_target_id!r} is not declared in rights-review.json."
        )
    rights_assets = {item["id"]: item for item in rights_review.get("assets", [])}
    required_assets = rights_target.get("required_assets") or []
    if not required_assets or any(asset_id not in rights_assets for asset_id in required_assets):
        raise ValueError(
            f"Rights Review target {rights_target_id!r} refers to missing or empty asset scopes."
        )
    applicable_licenses = {
        str(rights_assets[asset_id]["review"].get("license_identifier")).casefold()
        for asset_id in required_assets
        if rights_assets[asset_id]["review"].get("license_identifier")
    }
    manifest_license = str(license_data["identifier"]).casefold()
    if not applicable_licenses or applicable_licenses != {manifest_license}:
        raise ValueError(
            "Publication license does not match the license decision(s) recorded for "
            f"Rights Review target {rights_target_id!r}: {sorted(applicable_licenses)}."
        )
    version = str(manifest.get("version") or "")
    file_name = str((manifest.get("full_text") or {}).get("pdf_artifact") or "")
    title = str(manifest.get("title") or "")
    if not version or not title or not file_name.lower().endswith(".pdf"):
        raise ValueError("Publication manifest is missing title, version, or PDF artifact name.")
    archive = manifest.get("archive") or {}
    identifiers = archive.get("related_identifiers") or []
    if not isinstance(identifiers, list):
        raise ValueError("archive.related_identifiers must be an array.")
    for item in identifiers:
        if not isinstance(item, dict) or not item.get("identifier") or not item.get("relation"):
            raise ValueError("Every related identifier needs identifier and relation.")
    doi = (manifest.get("doi") or {}).get("version")
    urls = {
        "project": publisher.get("project_url"),
        "repository": publisher.get("source_repository_url"),
    }
    web = manifest.get("web_publication") or {}
    slug = web.get("slug")
    if not urls["project"] or not urls["repository"] or not slug:
        raise ValueError("Manifest must define project, source repository, and web publication URLs.")
    base = str(urls["project"]).rstrip("/")
    urls["overview"] = f"{base}/publications/{slug}/{version}/"
    urls["full_text"] = f"{base}/publications/{slug}/{version}/full-text/"
    figshare_limit = int(publisher.get("figshare_related_materials_limit", 5))
    if figshare_limit < 1:
        raise ValueError("Figshare related-material linkout limit must be positive.")
    pdf_language = str(publisher.get("pdf_language") or "").strip()
    if not pdf_language:
        raise ValueError("Publication manifest must declare publisher_metadata.pdf_language.")
    pdf_validation = manifest.get("pdf_validation") or {}
    if not isinstance(pdf_validation, dict):
        raise ValueError("pdf_validation must be an object.")
    if int(pdf_validation.get("minimum_pages", 3)) < 1:
        raise ValueError("pdf_validation.minimum_pages must be positive.")
    if int(pdf_validation.get("minimum_equations", 0)) < 0:
        raise ValueError("pdf_validation.minimum_equations cannot be negative.")
    for key in ("required_terms", "required_sections", "same_page_groups"):
        if key in pdf_validation and not isinstance(pdf_validation[key], list):
            raise ValueError(f"pdf_validation.{key} must be an array.")
    return {
        "schema_version": "1.0.0",
        "publication_id": str(manifest.get("id") or ""),
        "version": version,
        "title": title,
        "subtitle": manifest.get("subtitle"),
        "abstract": abstract,
        "authors": authors,
        "pdf": {
            "filename": file_name,
            "scope": archive.get("scope"),
            "language": pdf_language,
        },
        "pdf_validation": pdf_validation,
        "license": {
            "name": license_data.get("name"),
            "identifier": str(license_data["identifier"]).lower(),
            "url": license_data["url"],
        },
        "deposit": {
            "upload_type": publisher.get("upload_type", "publication"),
            "publication_type": publisher.get("publication_type", "preprint"),
            "access_right": publisher.get("access_right", "open"),
            "language": publisher.get("language", "eng"),
        },
        "keywords": keywords,
        "rights_review": {
            "deposit_provider": deposit_provider,
            "target_id": rights_target_id,
            "status": rights_target.get("status"),
            "required_assets": required_assets,
        },
        "keyword_profile": {
            "id": profile_id,
            "registry_version": registry["registry_version"],
            "registry_commit": source.get("source_commit"),
            "registry_sha256": expected_source["source_sha256"],
            "registry_blob_sha": expected_source["source_blob_sha"],
        },
        "references": references,
        "related_identifiers": identifiers,
        "zenodo_doi": doi,
        "urls": urls,
        "figshare": {
            "category_profile_id": publisher.get("figshare_category_profile_id", "dio-mf"),
            "related_materials_linkout_limit": figshare_limit,
        },
        "legacy_title": publisher.get("legacy_title"),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--references", type=Path, required=True)
    parser.add_argument("--full-text", type=Path, required=True)
    parser.add_argument("--keyword-registry", type=Path, required=True)
    parser.add_argument("--keyword-snapshot", type=Path, required=True)
    parser.add_argument("--rights-review", type=Path, required=True)
    parser.add_argument("--deposit-provider", choices=("zenodo", "figshare"), required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    registry_bytes = args.keyword_registry.read_bytes()
    bundle = build_bundle(
        read_json(args.manifest),
        read_json(args.references),
        args.full_text.read_text(encoding="utf-8"),
        json.loads(registry_bytes.decode("utf-8")),
        read_json(args.keyword_snapshot),
        registry_bytes,
        read_json(args.rights_review),
        args.deposit_provider,
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(bundle, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "publication_id": bundle["publication_id"],
        "version": bundle["version"],
        "keywords": len(bundle["keywords"]),
        "references": len(bundle["references"]),
        "keyword_profile": bundle["keyword_profile"],
        "rights_review": bundle["rights_review"],
        "output": str(args.output),
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
