#!/usr/bin/env python3
"""Build a deterministic DIO-MF evidence package and validate AI editorial artifacts.

This module never calls an AI provider and never changes publication or rights state.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build as build_script

PIPELINE_VERSION = "1.0.0"
AUTHOR = "Daniel Beránek"


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def canonical_json(value) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def build_evidence_package() -> dict:
    framework, metrics, methods, references, publication, records, registry = build_script.load_and_validate()
    source_paths = [
        Path("data/framework.json"),
        Path("data/methods.json"),
        Path("data/references.json"),
        Path("data/publications.json"),
        Path("data/publication.json"),
        *sorted(Path("data/metrics").glob("*.json")),
    ]
    schema_paths = sorted(Path("schemas").glob("*.schema.json"))
    sources = []
    for relative in source_paths + schema_paths:
        raw = (ROOT / relative).read_bytes()
        sources.append({
            "path": relative.as_posix(),
            "sha256": sha256_bytes(raw),
            "kind": "schema" if relative.parts[0] == "schemas" else "canonical_data",
        })

    protected_metrics = []
    for metric in metrics:
        protected_metrics.append({
            "id": metric["id"],
            "slug": metric["slug"],
            "status": metric["status"],
            "equation": metric["equation"],
        })

    package = {
        "schema_version": "1.0.0",
        "pipeline_version": PIPELINE_VERSION,
        "framework_version": framework["version"],
        "generated_from_commit": os.environ.get("GITHUB_SHA"),
        "source_repository": "https://github.com/dan-beranek/dio-measurement-framework",
        "sources": sources,
        "framework": framework,
        "metrics": metrics,
        "methods": methods,
        "references": references,
        "publication": publication,
        "publication_boundary": {
            "document_status": publication["document_status"],
            "release_status": publication["release_status"],
            "published_at": publication.get("published_at"),
            "archive_enabled": publication["archive"].get("enabled", False),
            "doi_version": publication.get("doi", {}).get("version"),
            "doi_concept": publication.get("doi", {}).get("concept"),
            "note": "Evidence-package generation does not authorize publication, archive deposits, or DOI assignment.",
        },
        "protected_invariants": {
            "methodological_principle": framework["principle"],
            "framework_version": framework["version"],
            "metric_records": protected_metrics,
            "publication_state": {
                "document_status": publication["document_status"],
                "release_status": publication["release_status"],
                "published_at": publication.get("published_at"),
                "archive_enabled": publication["archive"].get("enabled", False),
                "doi": publication.get("doi", {}),
            },
        },
        "allowed_claim_classes": [
            "source_descriptive",
            "methodological",
            "limitation",
            "proposed_hypothesis",
        ],
        "prohibited_claim_classes": [
            "empirical_result",
            "validated_effectiveness",
            "causal_effect",
            "universal_performance_claim",
        ],
        "editorial_constraints": [
            "Do not invent empirical observations, results, datasets, sample sizes, benchmarks, or validation.",
            "Do not alter equations, metric identifiers, metric statuses, framework version, or publication state.",
            "Do not fabricate citations or attribute claims to sources absent from this package.",
            "Distinguish a proposed hypothesis from an observed or validated result.",
            "Preserve interpretation limits, open questions, and operationalization requirements.",
        ],
    }
    package["package_sha256"] = sha256_bytes(canonical_json(package).encode("utf-8"))
    return package


def validate_schema(instance: dict, schema_path: Path) -> None:
    schema = load_json(schema_path)
    Draft202012Validator.check_schema(schema)
    errors = sorted(Draft202012Validator(schema).iter_errors(instance), key=lambda e: list(e.path))
    if errors:
        raise ValueError("; ".join(f"{'/'.join(map(str, e.path))}: {e.message}" for e in errors))


def source_paths(evidence: dict) -> set[str]:
    return {item["path"] for item in evidence["sources"] if item["kind"] == "canonical_data"}


def verify_evidence_integrity(evidence: dict) -> None:
    validate_schema(evidence, ROOT / "schemas" / "editorial-evidence.schema.json")
    package_body = dict(evidence)
    recorded_digest = package_body.pop("package_sha256", None)
    actual_digest = sha256_bytes(canonical_json(package_body).encode("utf-8"))
    if not recorded_digest or recorded_digest != actual_digest:
        raise ValueError("Evidence package digest is invalid.")
    for source in evidence["sources"]:
        path = (ROOT / source["path"]).resolve()
        if not path.is_relative_to(ROOT) or not path.is_file():
            raise ValueError(f"Evidence source is missing or outside the repository: {source['path']}")
        actual_source_digest = sha256_bytes(path.read_bytes())
        if actual_source_digest != source["sha256"]:
            raise ValueError(f"Evidence source changed after package generation: {source['path']}")


def validate_source_refs(refs: list[str], evidence: dict) -> None:
    available = source_paths(evidence)
    for ref in refs:
        path = ref.split("#", 1)[0]
        if path not in available:
            raise ValueError(f"Claim cites a source absent from the evidence package: {ref}")


def validate_draft(evidence: dict, draft: dict) -> None:
    verify_evidence_integrity(evidence)
    validate_schema(draft, ROOT / "schemas" / "editorial-draft.schema.json")
    if draft["evidence_package_sha256"] != evidence["package_sha256"]:
        raise ValueError("Draft is bound to a different evidence package.")
    if draft["protected_invariants"] != evidence["protected_invariants"]:
        raise ValueError("Protected invariants differ from the deterministic evidence package.")
    if not draft["claims"]:
        raise ValueError("Editorial draft must contain a claim inventory.")
    claim_ids = [claim["id"] for claim in draft["claims"]]
    if len(claim_ids) != len(set(claim_ids)):
        raise ValueError("Duplicate claim IDs in editorial draft.")
    manuscript = draft["manuscript_markdown"]
    for metric in evidence["protected_invariants"]["metric_records"]:
        equation = metric["equation"]
        for key in ("latex", "plain"):
            value = equation.get(key)
            if value and value not in manuscript:
                raise ValueError(f"Protected equation text missing or altered for metric {metric['id']} ({key}).")
    for change in draft["editorial_change_log"]:
        validate_source_refs(change["source_refs"], evidence)
    for claim in draft["claims"]:
        if claim["claim_class"] not in evidence["allowed_claim_classes"]:
            raise ValueError(f"Prohibited or unsupported claim class: {claim['claim_class']}")
        validate_source_refs(claim["source_refs"], evidence)


def validate_review(evidence: dict, draft: dict, review: dict) -> None:
    validate_schema(review, ROOT / "schemas" / "editorial-review.schema.json")
    validate_draft(evidence, draft)
    if review["evidence_package_sha256"] != evidence["package_sha256"]:
        raise ValueError("Review is bound to a different evidence package.")
    draft_digest = sha256_bytes(canonical_json(draft).encode("utf-8"))
    if review["draft_sha256"] != draft_digest:
        raise ValueError("Review is bound to a different editorial draft.")
    if review["reviewer"].strip().casefold() == AUTHOR.casefold():
        raise ValueError("Critical review must be independent of the named author.")
    expected = {claim["id"] for claim in draft["claims"]}
    audit_ids = [item["claim_id"] for item in review["claim_audit"]]
    audited = set(audit_ids)
    if len(audit_ids) != len(audited) or expected != audited:
        raise ValueError("Every draft claim must appear exactly once in the independent claim audit.")
    if review["review_status"] != "complete":
        raise ValueError("Independent critical review is not complete.")
    if any(item["disposition"] != "supported" for item in review["claim_audit"]):
        raise ValueError("Claim audit contains unsupported or revision-required claims.")
    if any(item["severity"] in {"critical", "major"} and item["status"] != "resolved" for item in review["findings"]):
        raise ValueError("Critical or major review findings remain unresolved.")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    evidence_cmd = sub.add_parser("build-evidence")
    evidence_cmd.add_argument("--output", default="build/evidence/dio-mf-evidence.json")
    draft_cmd = sub.add_parser("validate-draft")
    draft_cmd.add_argument("--evidence", required=True)
    draft_cmd.add_argument("--draft", required=True)
    review_cmd = sub.add_parser("validate-review")
    review_cmd.add_argument("--evidence", required=True)
    review_cmd.add_argument("--draft", required=True)
    review_cmd.add_argument("--review", required=True)
    args = parser.parse_args()
    try:
        if args.command == "build-evidence":
            output = (ROOT / args.output).resolve()
            if not output.is_relative_to(ROOT):
                raise ValueError("Evidence output must remain inside the repository.")
            package = build_evidence_package()
            validate_schema(package, ROOT / "schemas" / "editorial-evidence.schema.json")
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_text(json.dumps(package, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print(f"Evidence package written: {output.relative_to(ROOT)}")
        elif args.command == "validate-draft":
            validate_draft(load_json(Path(args.evidence)), load_json(Path(args.draft)))
            print("Editorial draft passed structural, source-traceability, and invariant checks.")
        else:
            validate_review(
                load_json(Path(args.evidence)),
                load_json(Path(args.draft)),
                load_json(Path(args.review)),
            )
            print("Independent critical review and claim audit passed.")
    except Exception as exc:
        print(f"Editorial pipeline validation failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
