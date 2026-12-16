import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import build
from publications import (
    export_publications_index,
    load_publication_records,
    render_publication_page_content,
)
from markdown_to_html import normalize_full_text_markdown, render_markdown_document
from site_metadata import generate_discovery


class WebPublicationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        (
            cls.framework,
            cls.metrics,
            cls.methods,
            cls.references,
            cls.primary,
            cls.records,
            cls.registry,
        ) = build.load_and_validate()
        cls.site_config = build.load_site_config()

    def test_appendix_equation_check_uses_manifest_registered_manuscript(self):
        manifest = json.loads(
            (ROOT / "data" / "publication.json").read_text(encoding="utf-8")
        )
        self.assertEqual(
            manifest["full_text"]["source"],
            "publications/DIO-MF-Preprint-Draft-0.1.0-Revision-10.md",
        )
        import check_preprint_appendix_equations as appendix_check
        self.assertEqual(
            appendix_check.registered_manuscript_path(),
            ROOT / manifest["full_text"]["source"],
        )

    def test_preprint_bibliographic_title_and_configuration_scope_are_consistent(self):
        title = "From Metric Values to Configurations: A Multi-Metric Methodology for Observing Digital Identity Representations within Digital Identity Optimization (DIO)"
        self.assertEqual(self.primary["title"], title)
        manuscript = Path(ROOT / self.primary["full_text"]["source"]).read_text(
            encoding="utf-8"
        )
        self.assertEqual(manuscript.splitlines()[0], f"# {title}")
        self.assertIn("**Affiliation:** Independent Researcher, Brno, Czech Republic", manuscript)
        self.assertNotIn("digital identity configurations", manuscript.casefold())
        self.assertIn("metric configurations derived from observations", manuscript.casefold())

        codemeta = json.loads((ROOT / "codemeta.json").read_text(encoding="utf-8"))
        self.assertEqual(codemeta["referencePublication"]["name"], title)
        preamble = (ROOT / "templates" / "pdf-preamble.tex").read_text(encoding="utf-8")
        self.assertIn(f"pdftitle={{{title}}}", preamble)

    def test_registry_loads_a_single_explicit_primary_record(self):
        self.assertEqual(len(self.records), 1)
        self.assertTrue(self.records[0]["primary"])
        self.assertEqual(self.records[0]["manifest"]["id"], "dio-mf-preprint")
        self.assertEqual(
            self.records[0]["route"],
            "publications/dio-measurement-framework/0.1.0/",
        )

    def test_published_preprint_manifest_tracks_pdf_only_zenodo_record(self):
        self.assertEqual(self.primary["author"]["affiliation"], "Independent Researcher, Brno, Czech Republic")
        self.assertEqual(self.primary["doi"]["concept"], "10.5281/zenodo.25141903")
        self.assertEqual(
            self.primary["doi"]["concept_url"],
            "https://doi.org/10.5281/zenodo.25141903",
        )
        self.assertEqual(self.primary["doi"]["version"], "10.5281/zenodo.25141904")
        self.assertEqual(
            self.primary["doi"]["version_url"],
            "https://doi.org/10.5281/zenodo.25141904",
        )
        self.assertTrue(self.primary["archive"]["enabled"])
        self.assertEqual(self.primary["archive"]["status"], "published")
        self.assertEqual(
            self.primary["archive"]["scope"],
            "pdf_only_full_text_preprint",
        )
        self.assertEqual(
            self.primary["archive"]["record_url"],
            "https://zenodo.org/records/25141904",
        )
        self.assertEqual(
            self.primary["archive"]["publication_date"],
            "2026-12-13",
        )
        related = {
            (item["identifier"], item["relation"])
            for item in self.primary["archive"]["related_identifiers"]
        }
        self.assertEqual(len(related), 13)
        self.assertEqual(
            related,
            {
                ("10.1016/S0169-7552(98)00110-X", "cites"),
                ("10.1111/j.1745-3984.2001.tb01130.x", "cites"),
                ("10.14778/1920841.1920904", "cites"),
                ("10.1037/0003-066X.50.9.741", "cites"),
                ("https://ilpubs.stanford.edu:8090/422/", "cites"),
                ("10.1002/j.1538-7305.1948.tb01338.x", "cites"),
                ("10.1038/sdata.2016.18", "cites"),
                ("10.18653/v1/N19-1100", "cites"),
                ("10.5281/zenodo.24085589", "isDerivedFrom"),
                ("https://method.danielberanek.cz/", "isDocumentedBy"),
                ("https://github.com/dan-beranek/dio-measurement-framework", "isSupplementedBy"),
                (
                    "https://method.danielberanek.cz/publications/dio-measurement-framework/0.1.0/full-text/",
                    "isIdenticalTo",
                ),
                (
                    "https://method.danielberanek.cz/publications/dio-measurement-framework/0.1.0/",
                    "isSupplementedBy",
                ),
            },
        )
        self.assertFalse(self.primary["source_repository_archive"]["enabled"])
        codemeta = json.loads((ROOT / "codemeta.json").read_text(encoding="utf-8"))
        self.assertEqual(
            codemeta["referencePublication"]["identifier"],
            "https://doi.org/10.5281/zenodo.25141904",
        )

    def test_web_release_does_not_require_a_zenodo_doi(self):
        manifest = copy.deepcopy(self.primary)
        manifest["document_status"] = "released"
        manifest["release_status"] = "released"
        manifest["published_at"] = "2026-12-09T03:30:00+01:00"
        manifest["archive"]["enabled"] = False
        manifest["doi"]["version"] = None

        with tempfile.TemporaryDirectory() as temp_dir:
            data_root = Path(temp_dir)
            (data_root / "preprint.json").write_text(
                json.dumps(manifest), encoding="utf-8"
            )
            registry = {
                "records": [
                    {"id": manifest["id"], "manifest": "preprint.json", "primary": True}
                ]
            }
            records = load_publication_records(
                data_root,
                registry,
                build.read_json(ROOT / "schemas" / "publication.schema.json"),
            )
        self.assertEqual(records[0]["manifest"]["release_status"], "released")

    def test_registry_rejects_duplicate_publication_ids(self):
        duplicate_registry = copy.deepcopy(self.registry)
        duplicate_registry["records"].append(copy.deepcopy(duplicate_registry["records"][0]))
        with self.assertRaisesRegex(ValueError, "Duplicate publication IDs"):
            load_publication_records(
                build.DATA,
                duplicate_registry,
                build.read_json(ROOT / "schemas" / "publication.schema.json"),
            )

    def test_publication_page_contains_the_canonical_methodological_content(self):
        page = render_publication_page_content(
            self.framework,
            self.metrics,
            self.methods,
            self.references,
            self.primary,
            build.render_math_equation,
            build.STATUS,
            self.site_config,
        )
        self.assertEqual(
            page["canonical_path"],
            "/publications/dio-measurement-framework/0.1.0/",
        )
        self.assertIn("A metric value is an aggregate description", page["body"])
        self.assertIn("Affiliation:</strong> Independent Researcher, Brno, Czech Republic", page["body"])
        self.assertIn("Independent Researcher, Brno, Czech Republic", page["head_extra"])
        self.assertIn("Cross-Metric Pattern Analysis", page["body"])
        self.assertIn("Initial metric catalogue", page["body"])
        self.assertIn("@type", page["head_extra"])
        self.assertIn("ScholarlyArticle", page["head_extra"])
        self.assertEqual(page["body"].count('id="development"'), 1)
        self.assertIn('id="next-steps"', page["body"])

    def test_math_is_escaped_for_html_before_mathjax(self):
        page = render_publication_page_content(
            self.framework,
            self.metrics,
            self.methods,
            self.references,
            self.primary,
            build.render_math_equation,
            build.STATUS,
            self.site_config,
        )
        self.assertIn("&lt;", page["body"])
        self.assertNotIn("i<j", page["body"])

    def test_released_record_is_linked_and_article_content_is_renderable(self):
        rendered = build.render_site(
            self.framework,
            self.metrics,
            self.methods,
            self.site_config,
            self.registry,
            self.records,
        )
        catalogue = rendered["publications/index.html"]
        self.assertIn('href="dio-measurement-framework/0.1.0/"', catalogue)
        page = build.render_publication_page_content(
            self.framework,
            self.metrics,
            self.methods,
            self.references,
            self.primary,
            build.render_math_equation,
            build.STATUS,
            self.site_config,
        )
        self.assertEqual(
            page["canonical_path"],
            "/publications/dio-measurement-framework/0.1.0/",
        )
        self.assertIn("DIO Measurement Methodology", page["body"])

    def test_unreleased_record_appears_in_catalogue_but_article_is_preview_only(self):
        unreleased_records = copy.deepcopy(self.records)
        unreleased = unreleased_records[0]["manifest"]
        unreleased["document_status"] = "in_development"
        unreleased["release_status"] = "not_released"
        unreleased["published_at"] = None
        rendered = build.render_site(
            self.framework,
            self.metrics,
            self.methods,
            self.site_config,
            self.registry,
            unreleased_records,
        )
        self.assertIn("Publications", rendered["publications/index.html"])
        self.assertIn("In development", rendered["publications/index.html"])
        self.assertNotIn(
            "publications/dio-measurement-framework/0.1.0/index.html",
            rendered,
        )

    def test_publications_catalogue_links_to_both_views(self):
        rendered = build.render_site(
            self.framework,
            self.metrics,
            self.methods,
            self.site_config,
            self.registry,
            self.records,
        )
        catalogue = rendered["publications/index.html"]
        self.assertIn('href="dio-measurement-framework/0.1.0/"', catalogue)
        self.assertIn(
            'href="dio-measurement-framework/0.1.0/full-text/"',
            catalogue,
        )
        self.assertIn(
            'role="group" aria-label="Publication representations"',
            catalogue,
        )
        self.assertEqual(catalogue.count('class="publication-format-button"'), 2)
        self.assertIn(
            '<span class="publication-format-button-title">Structured overview</span>',
            catalogue,
        )
        self.assertIn(
            '<span class="publication-format-button-title">Full-text</span>',
            catalogue,
        )
        self.assertNotIn("publication-format-button-description", catalogue)
        self.assertIn("<h2>From Metric Values to Configurations: A Multi-Metric Methodology for Observing Digital Identity Representations within Digital Identity Optimization (DIO)</h2>", catalogue)
        self.assertNotIn("<h2><a href=", catalogue)
        structured = build.render_publication_page_content(
            self.framework,
            self.metrics,
            self.methods,
            self.references,
            self.primary,
            build.render_math_equation,
            build.STATUS,
            self.site_config,
        )
        self.assertIn('href="full-text/"', structured["body"])

    def test_full_text_markdown_renders_long_form_structure_and_math(self):
        source_path = ROOT / self.primary["full_text"]["source"]
        manuscript = source_path.read_text(encoding="utf-8")
        prepared = normalize_full_text_markdown(manuscript)
        body, toc = render_markdown_document(prepared)
        self.assertEqual(prepared.count(r"\(") - manuscript.count(r"\("), 10)
        self.assertGreaterEqual(body.count('class="math inline"'), 10)
        self.assertIn("From Metric Values to Configurations", body)
        self.assertIn("Version and reproducibility note", body)
        self.assertIn("A metric value is an aggregate description", body)
        self.assertIn('<h2 id="3-measurement-architecture">3. Measurement architecture</h2>', body)
        self.assertIn("\n\n## 3. Measurement architecture", prepared)
        self.assertIn('class="full-text-table"', body)
        self.assertGreaterEqual(
            body.count('class="math display full-text-equation"'),
            10,
        )
        self.assertIn("appendix-a-canonical-metric-equation-strings", toc)
        self.assertNotIn("A Multi-Metric Methodology for Observing Digital Identity Representations", toc)
        self.assertNotIn("Working manuscript draft", body)

    def test_publication_export_and_discovery_expose_full_text_route(self):
        exported = export_publications_index(self.records)
        self.assertEqual(
            exported["records"][0]["full_text_path"],
            "/publications/dio-measurement-framework/0.1.0/full-text/",
        )
        discovery = generate_discovery(
            self.framework,
            self.metrics,
            self.methods,
            self.site_config,
            self.records,
        )
        self.assertIn(
            "/publications/dio-measurement-framework/0.1.0/full-text/",
            discovery["sitemap.xml"],
        )
        self.assertIn(
            "full-text manuscript",
            discovery["llms.txt"].casefold(),
        )

    def test_project_navigation_contains_publications(self):
        nav = build.render_project_navigation(self.site_config, ".", "publications")
        self.assertIn('href="./publications/"', nav)
        self.assertIn('aria-current="page"', nav)


if __name__ == "__main__":
    unittest.main()
