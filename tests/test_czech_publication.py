import html
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from build import load_site_config
from build_czech_publication import render_czech_publication_site


class CzechPublicationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        def read(path):
            return json.loads((ROOT / path).read_text(encoding="utf-8"))

        cls.framework = read("locales/cs/framework.json")
        cls.metrics = read("locales/cs/metric-specifications.json")["metrics"]
        cls.methods = read("locales/cs/methods.json")["methods"]
        cls.references = read("data/references.json")
        cls.publication = read("data/publication.json")
        cls.markdown = (ROOT / "publications/DIO-MF-Preprint-Draft-0.1.0-Revision-10.cs.md").read_text(encoding="utf-8")
        cls.pages = render_czech_publication_site(
            cls.framework, cls.metrics, cls.methods, cls.references, cls.publication,
            cls.markdown, load_site_config()
        )

    def test_all_three_czech_publication_routes_are_generated(self):
        expected = {
            "cs/publications/index.html",
            "cs/publications/dio-measurement-framework/0.1.0/index.html",
            "cs/publications/dio-measurement-framework/0.1.0/full-text/index.html",
        }
        self.assertEqual(set(self.pages), expected)

    def test_all_publication_pages_have_czech_language_and_reciprocal_alternates(self):
        for path, document in self.pages.items():
            with self.subTest(path=path):
                self.assertIn('<html lang="cs">', document)
                self.assertIn('rel="canonical"', document)
                self.assertIn('hreflang="en"', document)
                self.assertIn('hreflang="cs"', document)
                self.assertIn('"inLanguage":"cs"', document)

    def test_full_text_contains_complete_paper_structure_and_appendix(self):
        document = self.pages["cs/publications/dio-measurement-framework/0.1.0/full-text/index.html"]
        for phrase in (
            "Úvod", "Cross-Metric Pattern Analysis", "DIO-MF CMPA Demonstration 1.0.3",
            "Závěr", "Příloha A", "Poznámka k verzi a reprodukovatelnosti",
            "10.5281/zenodo.24085589", "EV-B-INDEPENDENT-ANCHOR",
        ):
            self.assertIn(phrase, document)

    def test_structured_overview_covers_all_twelve_metrics_and_methods(self):
        document = self.pages["cs/publications/dio-measurement-framework/0.1.0/index.html"]
        for metric in self.metrics:
            with self.subTest(metric=metric["id"]):
                self.assertIn(metric["id"], document)
                self.assertIn(metric["name"], document)
        for method in self.methods:
            with self.subTest(method=method["id"]):
                self.assertIn(method["name"], document)
        self.assertIn("další metrikou", document)
        self.assertIn("validovaná", document)
        self.assertIn("není empirickou validací", document)
        for reference in self.references:
            with self.subTest(reference=reference["id"]):
                self.assertIn(html.escape(reference["title"]), document)
                self.assertIn(reference["url"], document)


    def test_canonical_metric_equations_and_source_dois_are_preserved(self):
        for metric_file in (ROOT / "data" / "metrics").glob("*.json"):
            metric = json.loads(metric_file.read_text(encoding="utf-8"))
            latex = metric["equation"].get("latex")
            with self.subTest(metric=metric["id"]):
                if latex:
                    self.assertIn(latex, self.markdown)
                else:
                    self.assertIn(f'**{metric["id"]}:** `null`', self.markdown)
        source = (ROOT / "publications/DIO-MF-Preprint-Draft-0.1.0-Revision-10.md").read_text(encoding="utf-8")
        import re
        dois = set(re.findall(r"https://doi\\.org/[^\\s)]+", source))
        for doi in dois:
            with self.subTest(doi=doi):
                self.assertIn(doi, self.markdown)
        self.assertIn("## 7. Provenience, reprodukovatelnost a časová analýza", self.markdown)
        self.assertIn("## 11. Závěr", self.markdown)

    def test_publication_index_links_to_both_views(self):
        document = self.pages["cs/publications/index.html"]
        self.assertIn('href="dio-measurement-framework/0.1.0/"', document)
        self.assertIn('href="dio-measurement-framework/0.1.0/full-text/"', document)
        overview_page = self.pages["cs/publications/dio-measurement-framework/0.1.0/index.html"]
        self.assertIn('name="citation_doi" content="https://doi.org/10.5281/zenodo.25141904"', overview_page)


if __name__ == "__main__":
    unittest.main()
