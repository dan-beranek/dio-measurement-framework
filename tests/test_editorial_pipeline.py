import copy
import hashlib
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import editorial_pipeline as editorial


class EditorialPipelineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.evidence = editorial.build_evidence_package()

    def valid_draft(self):
        equations = []
        for metric in self.evidence["protected_invariants"]["metric_records"]:
            equation = metric["equation"]
            equations.extend(value for value in (equation.get("latex"), equation.get("plain")) if value)
        return {
            "schema_version": "1.0.0",
            "evidence_package_sha256": self.evidence["package_sha256"],
            "protected_invariants": copy.deepcopy(self.evidence["protected_invariants"]),
            "manuscript_markdown": "\n".join(equations) + "\nDraft manuscript.",
            "editorial_change_log": [{
                "section": "Introduction",
                "action": "restructure",
                "rationale": "Improve argument sequence.",
                "source_refs": ["data/framework.json"],
            }],
            "claims": [{
                "id": "C-001",
                "text": "The framework distinguishes metric specifications from empirical validation.",
                "claim_class": "methodological",
                "source_refs": ["data/framework.json#/commitments"],
            }],
        }

    def test_evidence_package_is_deterministic_and_schema_valid(self):
        first = editorial.build_evidence_package()
        second = editorial.build_evidence_package()
        self.assertEqual(first, second)
        editorial.validate_schema(first, ROOT / "schemas" / "editorial-evidence.schema.json")
        self.assertEqual(len(first["protected_invariants"]["metric_records"]), 12)
        self.assertEqual(first["publication_boundary"]["release_status"], "released")
        self.assertEqual(first["publication_boundary"]["document_status"], "released")
        self.assertTrue(first["publication_boundary"]["archive_enabled"])
        self.assertEqual(first["publication_boundary"]["doi_version"], "10.5281/zenodo.25141904")
        self.assertTrue(all(len(item["sha256"]) == 64 for item in first["sources"]))

    def test_valid_draft_passes(self):
        editorial.validate_draft(self.evidence, self.valid_draft())

    def test_empirical_result_claim_is_rejected(self):
        draft = self.valid_draft()
        draft["claims"][0]["claim_class"] = "empirical_result"
        with self.assertRaisesRegex(ValueError, "Prohibited or unsupported claim class"):
            editorial.validate_draft(self.evidence, draft)

    def test_untraceable_source_is_rejected(self):
        draft = self.valid_draft()
        draft["claims"][0]["source_refs"] = ["data/unknown-study.json"]
        with self.assertRaisesRegex(ValueError, "absent from the evidence package"):
            editorial.validate_draft(self.evidence, draft)

    def test_changed_protected_metric_status_is_rejected(self):
        draft = self.valid_draft()
        draft["protected_invariants"]["metric_records"][0]["status"] = "validated_for_declared_scope"
        with self.assertRaisesRegex(ValueError, "Protected invariants differ"):
            editorial.validate_draft(self.evidence, draft)

    def test_altered_equation_is_rejected(self):
        draft = self.valid_draft()
        equation = self.evidence["protected_invariants"]["metric_records"][0]["equation"]
        original = equation.get("latex") or equation["plain"]
        draft["manuscript_markdown"] = draft["manuscript_markdown"].replace(original, "ALTERED-EQUATION", 1)
        with self.assertRaisesRegex(ValueError, "Protected equation text missing or altered"):
            editorial.validate_draft(self.evidence, draft)

    def test_review_must_be_independent_and_audit_every_claim(self):
        draft = self.valid_draft()
        review = {
            "schema_version": "1.0.0",
            "evidence_package_sha256": self.evidence["package_sha256"],
            "draft_sha256": editorial.sha256_bytes(editorial.canonical_json(draft).encode("utf-8")),
            "reviewer": "Independent reviewer",
            "reviewer_type": "human",
            "independence_basis": "Separate reviewer with no authorship role in this manuscript.",
            "reviewed_at": "2026-12-09T05:00:00+01:00",
            "review_status": "complete",
            "findings": [],
            "claim_audit": [{
                "claim_id": "C-001",
                "disposition": "supported",
                "rationale": "Checked against the cited canonical source.",
            }],
        }
        editorial.validate_review(self.evidence, draft, review)
        review["reviewer"] = "Daniel Beránek"
        with self.assertRaisesRegex(ValueError, "independent"):
            editorial.validate_review(self.evidence, draft, review)

    def test_tampered_evidence_package_is_rejected(self):
        evidence = copy.deepcopy(self.evidence)
        evidence["framework"]["title"] = "Tampered"
        with self.assertRaisesRegex(ValueError, "digest is invalid"):
            editorial.verify_evidence_integrity(evidence)

    def test_change_log_cannot_cite_unknown_source(self):
        draft = self.valid_draft()
        draft["editorial_change_log"][0]["source_refs"] = ["data/not-in-evidence.json"]
        with self.assertRaisesRegex(ValueError, "absent from the evidence package"):
            editorial.validate_draft(self.evidence, draft)

    def test_duplicate_claim_audit_rows_are_rejected(self):
        draft = self.valid_draft()
        review = {
            "schema_version": "1.0.0",
            "evidence_package_sha256": self.evidence["package_sha256"],
            "draft_sha256": editorial.sha256_bytes(editorial.canonical_json(draft).encode("utf-8")),
            "reviewer": "Independent reviewer",
            "reviewer_type": "human",
            "independence_basis": "Separate reviewer.",
            "reviewed_at": "2026-12-09T05:00:00+01:00",
            "review_status": "complete",
            "findings": [],
            "claim_audit": [
                {"claim_id": "C-001", "disposition": "supported", "rationale": "Checked."},
                {"claim_id": "C-001", "disposition": "supported", "rationale": "Duplicate."}
            ],
        }
        with self.assertRaisesRegex(ValueError, "Every draft claim"):
            editorial.validate_review(self.evidence, draft, review)


if __name__ == "__main__":
    unittest.main()
