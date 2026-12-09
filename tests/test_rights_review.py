import copy
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import check_rights_review as rights


class RightsReviewProfileTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = rights.load_and_validate()

    def asset(self, asset_id="framework-specification"):
        return copy.deepcopy(
            next(item for item in self.manifest["assets"] if item["id"] == asset_id)
        )

    def test_content_snapshot_and_explanatory_changes_do_not_change_rights_profile(self):
        asset = self.asset()
        original = rights.asset_review_profile_digest(asset)

        asset["review"]["approved_content_digest"] = "a" * 64
        asset["review"]["rights_notes"] += " Additional implementation detail."
        asset["review"]["reviewed_by"] = "Different reviewer metadata"

        self.assertEqual(
            rights.asset_review_profile_digest(asset),
            original,
        )

    def test_license_or_rights_classification_change_changes_profile(self):
        asset = self.asset()
        original = rights.asset_review_profile_digest(asset)

        asset["review"]["license_decision"] = "all-rights-reserved"

        self.assertNotEqual(
            rights.asset_review_profile_digest(asset),
            original,
        )

    def test_external_material_inventory_change_changes_profile(self):
        asset = self.asset("software-and-build-system")
        original = rights.asset_review_profile_digest(asset)

        asset["review"]["external_materials"].append({
            "id": "new-library",
            "kind": "dependency",
            "source": "new-library in requirements.txt",
            "use": "New build dependency.",
            "license": "MIT",
            "distribution": "build-time dependency; not vendored",
        })

        self.assertNotEqual(
            rights.asset_review_profile_digest(asset),
            original,
        )

    def test_external_material_with_unassessed_license_blocks_review(self):
        asset = self.asset("software-and-build-system")
        asset["review"]["status"] = "approved"
        asset["review"]["reviewed_by"] = "Test reviewer"
        asset["review"]["reviewed_at"] = "2026-12-09T03:00:00+01:00"
        asset["review"]["external_materials"][0]["license"] = "unassessed"
        asset["review"]["approved_scope_digest"] = rights.asset_review_profile_digest(asset)

        problems = rights.assess_asset(
            asset,
            rights.asset_review_profile_digest(asset),
        )

        self.assertTrue(
            any("external material license is not assessed" in item for item in problems),
            problems,
        )

    def test_explicit_re_review_trigger_blocks_even_when_profile_digest_matches(self):
        asset = self.asset()
        asset["review"]["review_trigger"] = "new_third_party_material"
        asset["review"]["approved_scope_digest"] = rights.asset_review_profile_digest(asset)

        problems = rights.assess_asset(
            asset,
            rights.asset_review_profile_digest(asset),
        )

        self.assertTrue(
            any("re-review trigger is active" in item for item in problems),
            problems,
        )


    def test_content_snapshot_changes_are_audit_only(self):
        target = copy.deepcopy(
            next(item for item in self.manifest["targets"] if item["id"] == "github-pages")
        )
        content_snapshots = {
            asset["id"]: "a" * 64 for asset in self.manifest["assets"]
        }
        original = rights.publication_content_snapshot_digest(
            target, content_snapshots
        )
        content_snapshots["framework-specification"] = "b" * 64
        changed = rights.publication_content_snapshot_digest(
            target, content_snapshots
        )
        self.assertNotEqual(original, changed)

        profile_digests = {
            asset["id"]: rights.asset_review_profile_digest(asset)
            for asset in self.manifest["assets"]
        }
        profile_before = rights.publication_target_profile_digest(
            target, profile_digests
        )
        profile_after = rights.publication_target_profile_digest(
            target, profile_digests
        )
        self.assertEqual(profile_before, profile_after)

    def test_pending_publication_does_not_fail_development_validation(self):
        result = subprocess.run(
            [sys.executable, "scripts/check_rights_review.py", "--validate-only"],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_target_profile_changes_when_included_scope_changes(self):
        profiles = {
            asset["id"]: rights.asset_review_profile_digest(asset)
            for asset in self.manifest["assets"]
        }
        target = copy.deepcopy(
            next(item for item in self.manifest["targets"] if item["id"] == "github-pages")
        )
        original = rights.publication_target_profile_digest(target, profiles)

        target["decision_note"] = "Updated explanatory wording only."
        self.assertEqual(
            rights.publication_target_profile_digest(target, profiles),
            original,
        )

        target["required_assets"].append("archived-initial-drafts")
        self.assertNotEqual(
            rights.publication_target_profile_digest(target, profiles),
            original,
        )


if __name__ == "__main__":
    unittest.main()
