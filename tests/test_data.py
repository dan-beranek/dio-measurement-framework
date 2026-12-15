import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build as build_script

class CanonicalDataTests(unittest.TestCase):
    def test_schema_and_references_validate(self):
        result = subprocess.run(
            [sys.executable, "scripts/build.py", "--validate-only"],
            cwd=ROOT, capture_output=True, text=True
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_czech_localization_covers_all_metrics_and_preserves_canonical_contracts(self):
        framework, metrics, methods, references, publication, publication_records, publication_registry = build_script.load_and_validate()
        locale_specs = json.loads((ROOT / "locales" / "cs" / "metric-specifications.json").read_text(encoding="utf-8"))
        self.assertEqual({item["id"] for item in locale_specs["metrics"]}, {item["id"] for item in metrics})
        self.assertEqual(len(locale_specs["metrics"]), len(metrics))
        self.assertEqual(locale_specs["coverage_scope"], "full-specification-12-of-12")

    def test_twelve_individual_metric_records(self):
        self.assertEqual(len(list((ROOT / "data" / "metrics").glob("*.json"))), 12)

    def test_metric_ids_and_slugs_are_unique(self):
        records = [json.loads(path.read_text(encoding="utf-8")) for path in (ROOT / "data" / "metrics").glob("*.json")]
        self.assertEqual(len({x["id"] for x in records}), len(records))
        self.assertEqual(len({x["slug"] for x in records}), len(records))

    def test_web_preprint_and_pdf_only_zenodo_archive_are_separate(self):
        data = json.loads((ROOT / "data" / "publication.json").read_text(encoding="utf-8"))
        self.assertEqual(data["author"]["affiliation"], "Independent Researcher, Brno, Czech Republic")
        self.assertEqual(data["document_status"], "released")
        self.assertEqual(data["release_status"], "released")
        self.assertIsNotNone(data["published_at"])
        self.assertTrue(data["archive"]["enabled"])
        self.assertEqual(data["archive"]["status"], "published")
        self.assertEqual(data["archive"]["scope"], "pdf_only_full_text_preprint")
        self.assertEqual(data["doi"]["concept"], "10.5281/zenodo.25141903")
        self.assertEqual(data["doi"]["concept_url"], "https://doi.org/10.5281/zenodo.25141903")
        self.assertEqual(data["doi"]["version"], "10.5281/zenodo.25141904")
        self.assertEqual(data["doi"]["version_url"], "https://doi.org/10.5281/zenodo.25141904")
        self.assertEqual(data["archive"]["record_url"], "https://zenodo.org/records/25141904")
        self.assertFalse(data["source_repository_archive"]["enabled"])
        self.assertIsNone(data["source_repository_archive"]["doi"]["version"])



class CzechFrontendTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        site_config = build_script.load_site_config()
        framework = json.loads((ROOT / "locales" / "cs" / "framework.json").read_text(encoding="utf-8"))
        metrics = json.loads((ROOT / "locales" / "cs" / "metric-specifications.json").read_text(encoding="utf-8"))["metrics"]
        methods = json.loads((ROOT / "locales" / "cs" / "methods.json").read_text(encoding="utf-8"))["methods"]
        cls.pages = build_script.render_czech_site(framework, metrics, methods, site_config)

    def test_czech_renderer_generates_only_complete_localized_routes(self):
        self.assertEqual(len(self.pages), 15)
        self.assertIn("cs/index.html", self.pages)
        self.assertIn("cs/metrics/index.html", self.pages)
        self.assertIn("cs/methods/index.html", self.pages)
        for metric in json.loads((ROOT / "locales" / "cs" / "metric-specifications.json").read_text(encoding="utf-8"))["metrics"]:
            self.assertIn(f'cs/metrics/{metric["slug"]}/index.html', self.pages)

    def test_czech_pages_have_language_canonical_and_alternate_metadata(self):
        for path, document in self.pages.items():
            with self.subTest(path=path):
                self.assertIn('<html lang="cs">', document)
                self.assertIn('rel="canonical" href="https://method.danielberanek.cz/cs/', document)
                self.assertIn('hreflang="en"', document)
                self.assertIn('hreflang="cs"', document)
                self.assertIn('"inLanguage":"cs"', document)

    def test_czech_renderer_does_not_label_english_publication_route_as_translated(self):
        self.assertNotIn("cs/publications/index.html", self.pages)
        self.assertNotIn('>Publications<', self.pages["cs/index.html"])

class GeneratedFrontendTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        framework, metrics, methods, references, publication, publication_records, publication_registry = build_script.load_and_validate()
        site_config = build_script.load_site_config()
        generated = build_script.render_site(
            framework, metrics, methods, site_config, publication_registry, publication_records
        )
        cls.pages = {path: content for path, content in generated.items() if path.endswith(".html")}

    def test_internal_frontend_links_do_not_expose_index_html(self):
        for path, document in self.pages.items():
            with self.subTest(path=path):
                self.assertNotIn("index.html", document)

    def test_primary_navigation_links_resolve_to_vocab_domain(self):
        navigation = build_script.render_primary_navigation(build_script.load_site_config())
        expected_urls = [
            "https://vocab.danielberanek.cz/",
            "https://vocab.danielberanek.cz/dio-odi/",
            "https://vocab.danielberanek.cz/mappings/",
            "https://vocab.danielberanek.cz/metadata/",
            "https://vocab.danielberanek.cz/research-genealogy/",
            "https://vocab.danielberanek.cz/external-reception/",
            "https://vocab.danielberanek.cz/semantic-change-feed/",
            "https://method.danielberanek.cz/",
            "https://mcp.danielberanek.cz/",
            "https://danielberanek.cz/manifest-dio/",
        ]
        for url in expected_urls:
            with self.subTest(url=url):
                self.assertIn(f'href="{url}"', navigation)
        self.assertNotIn('href="/dio-odi/"', navigation)
        self.assertNotIn('href="/mappings/"', navigation)
        self.assertIn('aria-current="page"', navigation)

    def test_canonical_urls_use_directory_routes(self):
        self.assertIn('href="https://method.danielberanek.cz/"', self.pages["index.html"])
        self.assertIn('href="https://method.danielberanek.cz/metrics/"', self.pages["metrics/index.html"])
        self.assertIn('href="https://method.danielberanek.cz/methods/"', self.pages["methods/index.html"])
        metric_page = self.pages["metrics/semantic-coherence-index/index.html"]
        self.assertIn(
            'href="https://method.danielberanek.cz/metrics/semantic-coherence-index/"',
            metric_page
        )

    def test_homepage_renders_methodological_principle_in_english_only(self):
        homepage = self.pages["index.html"]
        self.assertIn(
            "A metric value is an aggregate description. A metric configuration is the object of observation. "
            "Relationships between configurations across metrics are the subject of research.",
            homepage,
        )
        self.assertNotIn("Metrická hodnota je agregovaný popis.", homepage)

    def test_equation_legends_are_contained_and_responsive(self):
        for path, document in self.pages.items():
            if not path.startswith("metrics/") or path == "metrics/index.html":
                continue
            with self.subTest(path=path):
                self.assertIn('class="table-wrap equation-legend-wrap"', document)
                self.assertIn('class="equation-legend"', document)
        css = (ROOT / "site" / "site.css").read_text(encoding="utf-8")
        self.assertIn(".mf-main .equation-legend-wrap", css)
        self.assertIn("overflow-x: auto", css)
        self.assertIn("table-layout: fixed", css)
        self.assertIn("overflow-wrap: anywhere", css)

    def test_mathjax_equations_escape_html_angle_brackets(self):
        sci_page = self.pages["metrics/semantic-coherence-index/index.html"]
        self.assertIn(chr(92) + "sum_{i&lt;j}", sci_page)
        self.assertNotIn(chr(92) + "sum_{i<j}", sci_page)
        escaped = build_script.render_math_equation(r"x_i<x_j")
        self.assertIn(r"x_i&lt;x_j", escaped)


if __name__ == "__main__":
    unittest.main()
