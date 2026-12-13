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
        urls = set(re.findall(r"https?://[^\s)>]+", source))
        for url in urls:
            with self.subTest(url=url):
                self.assertIn(url, czech)


    def test_ai_editorial_pipeline_translation_preserves_commands_and_schema_ids(self):
        source = (ROOT / "docs/ai-editorial-pipeline.md").read_text(encoding="utf-8")
        czech = (ROOT / "docs/localization/ai-editorial-pipeline.cs.md").read_text(encoding="utf-8")
        source_sections = [line for line in source.splitlines() if line.startswith("## ")]
        czech_sections = [line for line in czech.splitlines() if line.startswith("## ")]
        self.assertEqual(len(source_sections), len(czech_sections))
        self.assertEqual(source.count("```"), czech.count("```"))
        source_inline = re.sub(r"```.*?```", "", source, flags=re.DOTALL)
        identifiers = set(re.findall(r"`([^`]+)`", source_inline))
        for identifier in identifiers:
            with self.subTest(identifier=identifier):
                self.assertIn(identifier, czech)
        self.assertIn("CI neprovádí žádná volání poskytovatelů", czech)
        self.assertIn("Autorské schválení", czech)

    def test_short_czech_overview_is_preserved(self):
        overview = (ROOT / "README.cs-overview.md").read_text(encoding="utf-8")
        self.assertIn("český přehled repozitáře", overview)
        self.assertIn("docs/localization/cs-status.md", overview)


if __name__ == "__main__":
    unittest.main()
