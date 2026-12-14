import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class CzechDocumentationTests(unittest.TestCase):
    def test_readme_cs_preserves_full_section_structure_and_source_identifiers(self):
        source = (ROOT / "README.md").read_text(encoding="utf-8")
        czech = (ROOT / "README.cs.md").read_text(encoding="utf-8")
        source_sections = [line for line in source.splitlines() if line.startswith("## ")]
        czech_sections = [line for line in czech.splitlines() if line.startswith("## ")]
        self.assertEqual(len(source_sections), len(czech_sections))
        for number in range(1, 12):
            self.assertRegex(czech, rf"(?m)^## {number}\.")
        self.assertEqual(source.count("```"), czech.count("```"))
        self.assertFalse("\\u0060" in czech)

        source_inline = re.sub(r"```.*?```", "", source, flags=re.DOTALL)
        identifiers = set(re.findall(r"`([^`]+)`", source_inline))
        for identifier in identifiers:
            with self.subTest(identifier=identifier):
                self.assertIn(identifier, czech)

    def test_readme_cs_preserves_external_urls(self):
        source = (ROOT / "README.md").read_text(encoding="utf-8")
        czech = (ROOT / "README.cs.md").read_text(encoding="utf-8")
        urls = set(re.findall(r"https?://[^\s)\]>]+", source))
        for url in urls:
            with self.subTest(url=url):
                self.assertIn(url, czech)


    def test_ai_editorial_pipeline_translation_preserves_commands_and_schema_ids(self):
        source = (ROOT / "docs/ai-editorial-pipeline.md").read_text(encoding="utf-8")
        czech = (ROOT / "docs/localization/ai-editorial-pipeline.cs.md").read_text(encoding="utf-8")
        source_sections = [line for line in source.splitlines() if line.startswith("## ")]
        czech_sections = [line for line in czech.splitlines() if line.startswith("## ")]
        self.assertEqual(len(source_sections), len(czech_sections))
        self.assertIn("python scripts/editorial_pipeline.py build-evidence", czech)
        self.assertIn("schemas/editorial-draft.schema.json", czech)
        self.assertIn("schemas/editorial-review.schema.json", czech)
        for identifier in (
            "build/evidence/dio-mf-evidence.json", "editorial/draft.json",
            "reviews/critical-review.json", "manuscript/", "build/site/",
            "api-integr-runner", "OPENAI_API_KEY",
        ):
            with self.subTest(identifier=identifier):
                self.assertIn(identifier, czech)
        self.assertIn("CI neprovádí žádná volání poskytovatelů", czech)
        self.assertIn("Autorské schválení", czech)


    def test_asset_group_proposal_preserves_all_sections_identifiers_and_references(self):
        source = (ROOT / "docs/licensing-and-asset-groups-proposal.md").read_text(encoding="utf-8")
        czech = (ROOT / "docs/localization/licensing-and-asset-groups-proposal.cs.md").read_text(encoding="utf-8")
        self.assertEqual(
            len([line for line in source.splitlines() if line.startswith("## ")]),
            len([line for line in czech.splitlines() if line.startswith("## ")]),
        )
        identifiers = set(re.findall(r"`([^`]+)`", source))
        for identifier in identifiers:
            with self.subTest(identifier=identifier):
                self.assertIn(identifier, czech)
        urls = set(re.findall(r"https?://[^\s)\]>]+", source))
        for url in urls:
            with self.subTest(url=url):
                self.assertIn(url, czech)
        self.assertIn("bez licence pro celý projekt", czech)
        self.assertIn("no-license-asserted", czech)
        self.assertIn("REUSE Specification 3.3", czech)


    def test_all_versioned_cmpa_readmes_preserve_structure_and_machine_identifiers(self):
        for version in ("v1.0.0", "v1.0.1", "v1.0.2", "v1.0.3"):
            source_path = ROOT / "demonstrations" / "cmpa-case-002" / version / f"README-DIO-MF-CMPA-Demonstration-{version}.md"
            translated_path = ROOT / "docs" / "localization" / f"cmpa-case-002-{version}.cs.md"
            source = source_path.read_text(encoding="utf-8")
            czech = translated_path.read_text(encoding="utf-8")
            with self.subTest(version=version):
                self.assertEqual(
                    len([line for line in source.splitlines() if line.startswith("## ")]),
                    len([line for line in czech.splitlines() if line.startswith("## ")]),
                )
                self.assertEqual(source.count("```"), czech.count("```"))
                source_inline = re.sub(r"```.*?```", "", source, flags=re.DOTALL)
                identifiers = set(re.findall(r"`([^`]+)`", source_inline))
                for identifier in identifiers:
                    self.assertIn(identifier, czech)
                urls = set(re.findall(r"https?://[^\s)\]>]+", source))
                for url in urls:
                    self.assertIn(url, czech)

    def test_short_czech_overview_is_preserved(self):
        overview = (ROOT / "README.cs-overview.md").read_text(encoding="utf-8")
        self.assertIn("český přehled repozitáře", overview)
        self.assertIn("docs/localization/cs-status.md", overview)


if __name__ == "__main__":
    unittest.main()
