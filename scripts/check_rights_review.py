#!/usr/bin/env python3
"""Validate DIO-MF rights profiles and gate formal publication targets."""
from __future__ import annotations

import argparse
import fnmatch
import hashlib
import json
import os
import sys
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / "rights-review.json"
SCHEMA_PATH = ROOT / "schemas" / "rights-review.schema.json"

REVIEW_MODEL = "rights-profile-v2"
def canonical_digest(value):
    canonical = json.dumps(
        value, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()


def load_and_validate():
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema, format_checker=FormatChecker()).validate(manifest)

    if manifest["review_model"] != REVIEW_MODEL:
        raise ValueError(
            f"Unsupported rights review model: {manifest['review_model']!r}"
        )

    asset_ids = [item["id"] for item in manifest["assets"]]
    if len(asset_ids) != len(set(asset_ids)):
        raise ValueError("Duplicate asset identifiers in rights-review.json.")

    target_ids = [item["id"] for item in manifest["targets"]]
    if len(target_ids) != len(set(target_ids)):
        raise ValueError("Duplicate publication target identifiers in rights-review.json.")

    known_assets = set(asset_ids)
    for asset in manifest["assets"]:
        external_ids = [item["id"] for item in asset["review"]["external_materials"]]
        if len(external_ids) != len(set(external_ids)):
            raise ValueError(
                f"Duplicate external material identifiers in asset {asset['id']}."
            )

    for target in manifest["targets"]:
        unknown = set(target["required_assets"]) - known_assets
        if unknown:
            raise ValueError(
                f"Target {target['id']} refers to unknown assets: {', '.join(sorted(unknown))}"
            )

    return manifest


def asset_content_digest(asset):
    """Fingerprint current bytes for traceability; never used as an approval gate."""
    files = set()
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        relative = path.relative_to(ROOT).as_posix()
        if any(part in {".git", "__pycache__", ".venv", "build"} for part in Path(relative).parts):
            continue
        if any(fnmatch.fnmatchcase(relative, pattern) for pattern in asset["paths"]):
            files.add(relative)

    if not files:
        raise ValueError(f"No files matched the review scope for asset {asset['id']}.")

    digest = hashlib.sha256()
    digest.update(json.dumps(asset["paths"], sort_keys=True).encode("utf-8"))
    digest.update(b"\0")
    for relative in sorted(files):
        content_hash = hashlib.sha256((ROOT / relative).read_bytes()).digest()
        digest.update(relative.encode("utf-8"))
        digest.update(b"\0")
        digest.update(content_hash)
    return digest.hexdigest()


def asset_review_profile_digest(asset):
    """Fingerprint the reviewed rights basis, not the changing authored content."""
    review = asset["review"]
    profile = {
        "asset_id": asset["id"],
        "paths": sorted(asset["paths"]),
        "confidentiality": review["confidentiality"],
        "third_party_rights": review["third_party_rights"],
        "rights_basis": review["rights_basis"],
        "license_decision": review["license_decision"],
        "license_identifier": review["license_identifier"],
        "license_notes": review["license_notes"],
        "external_materials": sorted(
            review["external_materials"], key=lambda item: item["id"]
        ),
        "review_trigger": review["review_trigger"],
    }
    return canonical_digest(profile)


def publication_target_profile_digest(target, asset_profile_digests):
    target_scope = {
        "id": target["id"],
        "description": target["description"],
        "required_assets": sorted(target["required_assets"]),
        "asset_review_profiles": {
            asset_id: asset_profile_digests[asset_id]
            for asset_id in sorted(target["required_assets"])
        },
    }
    return canonical_digest(target_scope)


def publication_content_snapshot_digest(target, content_snapshots):
    """Fingerprint the current bytes included in a target; audit-only."""
    target_content = {
        "id": target["id"],
        "description": target["description"],
        "required_assets": sorted(target["required_assets"]),
        "asset_content_snapshots": {
            asset_id: content_snapshots[asset_id]
            for asset_id in sorted(target["required_assets"])
        },
    }
    return canonical_digest(target_content)


def all_digests(manifest):
    content_snapshots = {
        asset["id"]: asset_content_digest(asset) for asset in manifest["assets"]
    }
    asset_profiles = {
        asset["id"]: asset_review_profile_digest(asset) for asset in manifest["assets"]
    }
    target_content_snapshots = {
        target["id"]: publication_content_snapshot_digest(target, content_snapshots)
        for target in manifest["targets"]
    }
    target_profiles = {
        target["id"]: publication_target_profile_digest(target, asset_profiles)
        for target in manifest["targets"]
    }
    return content_snapshots, asset_profiles, target_content_snapshots, target_profiles


def assess_asset(asset, current_profile_digest):
    review = asset["review"]
    problems = []

    if review["status"] != "approved":
        problems.append("rights review is not approved")
    if review["confidentiality"] != "cleared":
        problems.append("confidentiality review is not cleared")
    if review["third_party_rights"] not in {"cleared", "not_applicable"}:
        problems.append("third-party rights review is not cleared")
    if review["rights_basis"] == "undecided":
        problems.append("applicable rights basis is not assessed")
    if review["rights_basis"] in {"mixed", "other"} and not review["rights_notes"]:
        problems.append("mixed or other rights basis requires explanatory notes")
    if review["license_decision"] == "undecided":
        problems.append("license decision is still undecided")
    if review["license_decision"] == "cc-by-4.0" and review["license_identifier"] != "CC-BY-4.0":
        problems.append("CC BY 4.0 decision must identify CC-BY-4.0")
    if review["license_decision"] == "other" and not review["license_identifier"]:
        problems.append("other license decision requires a license identifier")
    if review["license_decision"] == "mixed" and not review["license_notes"]:
        problems.append("mixed licensing requires component-level notes")
    if review["review_trigger"] != "none":
        problems.append(
            f"re-review trigger is active: {review['review_trigger']}"
        )
    for material in review["external_materials"]:
        if material["license"].strip().casefold() in {"unknown", "unassessed", "pending", "tbd"}:
            problems.append(
                f"external material license is not assessed: {material['id']}"
            )
    if not review["reviewed_by"] or not review["reviewed_at"]:
        problems.append("reviewer and review timestamp are required")
    if review["approved_scope_digest"] != current_profile_digest:
        problems.append("approved rights profile changed or has not yet been fingerprinted")

    return problems


def assess_target(target, assets, asset_profile_digests, target_profile_digest):
    problems = []
    if target["status"] != "approved":
        problems.append("publication target is not approved")
    if not target["reviewed_by"] or not target["reviewed_at"]:
        problems.append("target reviewer and timestamp are required")
    if target["approved_scope_digest"] != target_profile_digest:
        problems.append("approved publication scope changed or has not yet been fingerprinted")

    by_id = {asset["id"]: asset for asset in assets}
    for asset_id in target["required_assets"]:
        problems.extend(
            f"{asset_id}: {problem}"
            for problem in assess_asset(
                by_id[asset_id], asset_profile_digests[asset_id]
            )
        )
    return problems


def write_github_output(path, values):
    if not path:
        return
    with Path(path).open("a", encoding="utf-8") as handle:
        for key, value in values.items():
            output = str(value).lower() if isinstance(value, bool) else value
            handle.write(f"{key}={output}\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--validate-only",
        action="store_true",
        help="Validate the manifest, schema, and declared scopes.",
    )
    parser.add_argument(
        "--print-digests",
        action="store_true",
        help="Print content snapshots and stable rights/publication profile fingerprints.",
    )
    parser.add_argument(
        "--target",
        choices=["github-pages", "github-release", "zenodo-preprint", "figshare-preprint"],
    )
    parser.add_argument(
        "--require-approved",
        action="store_true",
        help="Exit non-zero unless the selected publication target is explicitly approved.",
    )
    parser.add_argument(
        "--github-output",
        help="Write an approved=true/false output for GitHub Actions.",
    )
    args = parser.parse_args()

    try:
        manifest = load_and_validate()
        (
            content_snapshots,
            asset_profiles,
            target_content_snapshots,
            target_profiles,
        ) = all_digests(manifest)

        if args.validate_only:
            print(
                f"Validated rights-review manifest ({REVIEW_MODEL}), "
                f"{len(asset_profiles)} asset profiles, and {len(target_profiles)} publication targets."
            )
            return 0

        if args.print_digests:
            print(json.dumps({
                "content_snapshots_audit_only": content_snapshots,
                "publication_content_snapshots_audit_only": target_content_snapshots,
                "asset_review_profiles": asset_profiles,
                "publication_target_profiles": target_profiles,
            }, indent=2))
            return 0

        if not args.target:
            parser.error("Specify --validate-only, --print-digests, or --target.")

        target = next(item for item in manifest["targets"] if item["id"] == args.target)
        problems = assess_target(
            target,
            manifest["assets"],
            asset_profiles,
            target_profiles[args.target],
        )
        approved = not problems

        print(
            f"Rights review for {args.target}: "
            f"{'APPROVED' if approved else 'PENDING / HOLD'}"
        )
        for problem in problems:
            print(f"- {problem}")

        write_github_output(args.github_output, {
            "approved": approved,
            "review_status": "approved" if approved else "pending",
        })

        summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
        if summary_path:
            with Path(summary_path).open("a", encoding="utf-8") as handle:
                handle.write(f"### Rights & Licensing Review: {args.target}\n\n")
                handle.write(
                    "**Approved**\n"
                    if approved
                    else "**Not approved — publication skipped.**\n"
                )
                if problems:
                    handle.write(
                        "\n" + "\n".join(f"- {problem}" for problem in problems) + "\n"
                    )

        if args.require_approved and not approved:
            return 1
        return 0
    except Exception as exc:
        print(f"Rights review check failed: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
