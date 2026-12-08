import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class CanonicalDataTests(unittest.TestCase):
    def test_schema_and_references_validate(self):
        result = subprocess.run(
            [sys.executable, "scripts/build.py", "--validate-only"],
            cwd=ROOT, capture_output=True, text=True
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_twelve_individual_metric_records(self):
        self.assertEqual(len(list((ROOT / "data" / "metrics").glob("*.json"))), 12)

    def test_metric_ids_and_slugs_are_unique(self):
        records = [json.loads(path.read_text(encoding="utf-8")) for path in (ROOT / "data" / "metrics").glob("*.json")]
        self.assertEqual(len({x["id"] for x in records}), len(records))
        self.assertEqual(len({x["slug"] for x in records}), len(records))

    def test_preprint_is_not_ready_or_released(self):
        data = json.loads((ROOT / "data" / "publication.json").read_text(encoding="utf-8"))
        self.assertEqual(data["release_status"], "not_released")
        self.assertFalse(data["archive"]["enabled"])

if __name__ == "__main__":
    unittest.main()
